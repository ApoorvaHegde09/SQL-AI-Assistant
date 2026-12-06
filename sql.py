
from dotenv import load_dotenv
load_dotenv()



import streamlit as st
import sqlite3
import pandas as pd
import os
from openai import OpenAI

# =========================
# PAGE CONFIG
# =========================


st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🧠",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown(
    """
    <style>
    .main {
        background-color: #0f172a;
    }

    .stApp {
        background: linear-gradient(to right, #0f172a, #1e293b);
        color: white;
    }

    h1, h2, h3 {
        color: #f8fafc;
    }

    .stButton>button {
        background-color: #2563eb;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
        border: none;
    }

    .stTextInput>div>div>input {
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# OPENROUTER CLIENT
# =========================

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

# =========================
# DATABASE
# =========================

DB_NAME = "ai_sql.db"

# =========================
# CREATE DATABASE CONNECTION
# =========================


def get_connection():
    return sqlite3.connect(DB_NAME)

# =========================
# AI SQL GENERATION
# =========================


def generate_sql(question):

    prompt = f"""
    You are an expert SQL assistant.

    Convert the user question into SQL.

    Important Rules:
    - Return only SQL query
    - No explanation
    - No markdown
    - Use SQLite syntax

    User Question:
    {question}
    """

    completion = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "system",
                "content": "You are an SQL expert"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    response = completion.choices[0].message.content

    cleaned_response = (
        response
        .replace("```sql", "")
        .replace("```", "")
        .strip()
    )

    return cleaned_response

# =========================
# EXECUTE QUERY
# =========================


def execute_query(query):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query)

    if query.strip().lower().startswith("select"):
        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]
        conn.close()
        return pd.DataFrame(rows, columns=columns)

    else:
        conn.commit()
        conn.close()
        return "Query Executed Successfully"

# =========================
# SIDEBAR
# =========================

st.sidebar.title("⚡ AI SQL Assistant")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🤖 AI Query Generator",
        "📝 Manual SQL Editor",
        "🛠 Create Table",
        "➕ Insert Data",
        "📊 Database Tables",
        "📈 Database Stats"
    ]
)

# =========================
# HOME PAGE
# =========================

if menu == "🏠 Home":

    st.title("🧠 AI SQL Assistant")

    st.markdown("""
    ### Features

    - Generate SQL using AI
    - Create database tables
    - Insert records
    - Execute manual SQL
    - View database tables
    - Database analytics
    - SQLite backend
    - OpenRouter LLM integration
    """)

# =========================
# AI QUERY GENERATOR
# =========================

elif menu == "🤖 AI Query Generator":

    st.title("🤖 AI SQL Generator")

    question = st.text_input(
        "Ask database question"
    )

    if st.button("Generate & Execute SQL"):

        try:

            sql_query = generate_sql(question)

            st.subheader("Generated SQL")
            st.code(sql_query, language="sql")

            result = execute_query(sql_query)

            st.subheader("Result")

            if isinstance(result, pd.DataFrame):
                st.dataframe(result, use_container_width=True)
            else:
                st.success(result)

        except Exception as e:
            st.error(f"Error: {e}")

# =========================
# MANUAL SQL EDITOR
# =========================

elif menu == "📝 Manual SQL Editor":

    st.title("📝 Manual SQL Editor")

    query = st.text_area(
        "Write SQL Query",
        height=200
    )

    if st.button("Execute Query"):

        try:

            result = execute_query(query)

            if isinstance(result, pd.DataFrame):
                st.dataframe(result, use_container_width=True)
            else:
                st.success(result)

        except Exception as e:
            st.error(f"Error: {e}")

# =========================
# CREATE TABLE
# =========================

elif menu == "🛠 Create Table":

    st.title("🛠 Create New Table")

    table_name = st.text_input("Table Name")

    columns = st.text_area(
        "Columns Definition",
        placeholder="id INTEGER PRIMARY KEY, name TEXT, age INTEGER"
    )

    if st.button("Create Table"):

        try:

            query = f"CREATE TABLE IF NOT EXISTS {table_name} ({columns})"

            execute_query(query)

            st.success(f"Table '{table_name}' created successfully")

        except Exception as e:
            st.error(f"Error: {e}")

# =========================
# INSERT DATA
# =========================

elif menu == "➕ Insert Data":

    st.title("➕ Insert Data")

    table_name = st.text_input("Table Name")

    columns = st.text_input(
        "Columns",
        placeholder="name, age"
    )

    values = st.text_input(
        "Values",
        placeholder="'John', 25"
    )

    if st.button("Insert Record"):

        try:

            query = f"INSERT INTO {table_name} ({columns}) VALUES ({values})"

            execute_query(query)

            st.success("Record inserted successfully")

        except Exception as e:
            st.error(f"Error: {e}")

# =========================
# VIEW TABLES
# =========================

elif menu == "📊 Database Tables":

    st.title("📊 Database Tables")

    try:

        query = "SELECT name FROM sqlite_master WHERE type='table';"

        tables = execute_query(query)

        st.dataframe(tables, use_container_width=True)

        selected_table = st.selectbox(
            "Select Table",
            tables["name"].tolist()
        )

        if selected_table:

            data = execute_query(
                f"SELECT * FROM {selected_table}"
            )

            st.subheader(f"Data from {selected_table}")

            st.dataframe(data, use_container_width=True)

    except Exception as e:
        st.error(f"Error: {e}")

# =========================
# DATABASE STATS
# =========================

elif menu == "📈 Database Stats":

    st.title("📈 Database Statistics")

    try:

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table';"
        )

        tables = cursor.fetchall()

        total_tables = len(tables)

        st.metric(
            "Total Tables",
            total_tables
        )

        for table in tables:

            table_name = table[0]

            cursor.execute(
                f"SELECT COUNT(*) FROM {table_name}"
            )

            count = cursor.fetchone()[0]

            st.write(f"📌 {table_name}: {count} rows")

        conn.close()

    except Exception as e:
        st.error(f"Error: {e}")

# SQL AI Assistant

An AI-powered SQL Assistant that allows users to interact with databases using natural language. Instead of manually writing SQL queries, users can enter questions or instructions in plain English, and the application generates SQL queries and displays the results.

## Features

- **Natural Language to SQL:** Convert user prompts into SQL queries automatically.
- **Database Connectivity:** Connect to and interact with databases.
- **Create Tables:** Create database tables using natural language instructions.
- **Insert Records:** Insert values into database tables.
- **Retrieve Data:** Fetch and display database records.
- **Interactive Interface:** Use a Streamlit-based interface to interact with the database.
- **Real-time Results:** View generated SQL queries and their execution results.

## Technology Stack

- Python
- Streamlit
- SQLite
- SQL
- API Integration
- Natural Language Processing

## Project Structure

```text
SQL-AI-Assistant/
│
├── sql.py              # Main application
├── sqlite.py           # SQLite database operations
├── sqlite copy.py      # Additional SQLite operations
├── requirements.txt    # Python dependencies
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ApoorvaHegde09/SQL-AI-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd SQL-AI-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the API key required by the application, using the environment variable name configured in `sql.py`.

**Note:** Never commit your `.env` file or expose API credentials publicly.

### 7. Run the Application

```bash
streamlit run sql.py
```

The application will start locally. Open the URL displayed in your terminal (usually `http://localhost:8501`) in your browser.

## How to Use

1. Start the Streamlit application.
2. Enter a natural language prompt describing the database operation.
3. Allow the application to generate the corresponding SQL query.
4. Execute the query against the connected database.
5. View the generated SQL statement and the resulting data.

## Example Prompts

- Create a table named Employees with ID, Name, and Salary columns.
- Insert employee records into the Employees table.
- Retrieve all employee records.
- Display employees whose salary is greater than 50000.
- Count the total number of records in a table.

## Future Enhancements

- Support for additional database systems.
- Improved SQL query validation and error handling.
- Query optimization and performance improvements.
- Enhanced conversational database interaction.


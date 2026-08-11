# Conversational SQL Analytics Agent

A Streamlit-based conversational database assistant that uses LangChain and Groq to translate natural-language questions into SQL queries and return understandable answers.

The application supports a bundled SQLite demonstration database and external MySQL databases.

## Features

- Ask database questions using natural language
- Connect to SQLite or MySQL
- Generate and execute SQL queries using a LangChain SQL Agent
- Inspect database schemas through `SQLDatabaseToolkit`
- Use read-only access for the bundled SQLite database
- Cache database connections for improved performance
- Display agent tool execution through Streamlit
- Maintain conversational messages using Streamlit session state

## Technologies

- Python
- Streamlit
- LangChain
- LangChain SQL Agent
- Groq API
- SQLAlchemy
- SQLite
- MySQL
- MySQL Connector

## Architecture

```text
User Question
      |
      v
Streamlit Chat Interface
      |
      v
Groq-hosted LLM
      |
      v
LangChain SQL Agent
      |
      v
SQLDatabaseToolkit
      |
      v
SQLAlchemy Engine
      |
      +------> SQLite
      |
      +------> MySQL
```

## Project Structure

```text
conversational-sql-agent/
├── app.py                 # Streamlit application
├── student.db             # Sample SQLite database
├── seed_database.py       # Creates and populates the sample database
├── requirements.txt       # Python dependencies
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd conversational-sql-agent
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux or macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

## Requirements

The `requirements.txt` file should contain:

```txt
streamlit
python-dotenv
langchain
langchain-community
langchain-groq
sqlalchemy
mysql-connector-python
```

## Running the Application

```bash
streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

## Using the SQLite Database

1. Select **Use SQLite Database (student.db)**.
2. Enter a valid Groq API key in the sidebar.
3. Ask a question about the student data.

Example questions:

```text
Show all students.
Which student has the highest marks?
List students with marks greater than 80.
How many students belong to each course?
What is the average mark?
List students studying Data Engineering.
```

The SQLite connection is opened in read-only mode, preventing the SQL agent from modifying the sample database.

## Using a MySQL Database

1. Select **Connect to MySQL Database**.
2. Enter the MySQL hostname, username, password and database name.
3. Enter a valid Groq API key.
4. Ask questions about the connected database.

Example hostname:

```text
127.0.0.1:3306
```

The selected database must already exist and be accessible from the computer running the application.

## Recreating the Sample Database

Run the database seed script only when `student.db` does not already exist:

```bash
python seed_database.py
```

The script creates the `STUDENT` table and inserts demonstration records.

Running it repeatedly against an existing database may cause a table-already-exists error.

## Security

- Never commit database passwords or API keys.
- Use a MySQL user with read-only permissions.
- Do not connect the agent to a production database using an administrator account.
- Validate and review generated SQL before allowing write operations.
- Keep `.env` and Streamlit secret files out of Git.

Recommended MySQL permissions for a demonstration:

```text
SELECT
SHOW VIEW
```

Avoid granting:

```text
INSERT
UPDATE
DELETE
DROP
ALTER
CREATE
```

## MongoDB Support

The current application does not support MongoDB.

It uses SQLAlchemy and LangChain's `SQLDatabase`, which are intended for relational SQL databases. MongoDB support would require a separate implementation using tools such as PyMongo and a MongoDB-specific query agent.

## Known Limitations

- MySQL accessibility depends on network and firewall configuration.
- LLM-generated SQL may occasionally be incorrect.
- The application does not currently visualize query results as charts.
- The chat history exists only during the Streamlit session.
- MongoDB and other NoSQL databases are not supported.

## Future Improvements

- Display the generated SQL query
- Add query approval before execution
- Add table and chart visualizations
- Export query results as CSV
- Add PostgreSQL support
- Add role-based database access
- Add structured error handling and query auditing
- Add automated tests

## Author

Rahul Patle  
NIT Sikkim
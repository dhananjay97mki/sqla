# SQL Generation Assistant

An AI-powered SQL Generation Assistant that converts Natural Language queries into optimized PostgreSQL SELECT statements using Google's Gemini API and executes them on a PostgreSQL database through a FastAPI backend. The application also explains the generated SQL in simple English and displays the query results in a modern React interface.

---

## Features

- Convert Natural Language to SQL
- AI-powered SQL generation using Gemini API
- Executes SQL on PostgreSQL
- SQL validation for security
- SQL explanation in simple English
- Responsive React frontend
- Copy SQL to clipboard
- Syntax highlighted SQL output
- Graceful fallback when Gemini API quota is unavailable
- REST API using FastAPI

---

## Project Architecture

```
                +--------------------+
                |   React Frontend   |
                +---------+----------+
                          |
                     HTTP Request
                          |
                          ▼
                +--------------------+
                |     FastAPI API    |
                +---------+----------+
                          |
         +----------------+----------------+
         |                                 |
         ▼                                 ▼
 Gemini API (NL → SQL)            PostgreSQL Database
         |                                 |
         +----------------+----------------+
                          |
                          ▼
                 SQL + Explanation
                          |
                          ▼
                   React Frontend
```

---

# Tech Stack

## Frontend

- React 18
- Vite
- Tailwind CSS
- Axios
- React Icons
- React Hot Toast
- React Syntax Highlighter

## Backend

- FastAPI
- Python
- PostgreSQL
- Psycopg2
- Google Gemini API
- Pydantic

---

# Project Structure

```
sqla/

│
├── backend/
│   ├── app.py
│   ├── db.py
│   ├── llm.py
│   ├── explain.py
│   ├── sql_validator.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │
│   ├── components/
│   │     Navbar.jsx
│   │     QueryBox.jsx
│   │     SQLCard.jsx
│   │     ExplanationCard.jsx
│   │     ResultTable.jsx
│   │
│   ├── services/
│   │     api.js
│   │
│   ├── App.jsx
│   ├── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── sample_database/
│   ├── schema.sql
│   └── data.sql
│
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone <repository-url>

cd sqla
```

---

## 2. Backend Setup

```bash
cd backend

pip install -r requirements.txt
```

Create a `.env` file

```env
API_KEY=YOUR_GEMINI_API_KEY

DB_NAME=sqla_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Start Backend

```bash
uvicorn app:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## 3. Frontend Setup

```bash
cd frontend

npm install
```

Install required packages

```bash
npm install axios react-icons react-hot-toast react-syntax-highlighter
```

Run React App

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# API Endpoint

## Generate SQL

```
POST /query
```

Request

```json
{
    "query":"Show all customers from Nagpur"
}
```

Response

```json
{
    "success": true,
    "generated_sql": "SELECT * FROM customers WHERE city='Nagpur';",
    "explanation": "Retrieves all customers whose city is Nagpur.",
    "results":[]
}
```

---

# Security

The backend validates every SQL query before execution.

Blocked SQL Commands:

- INSERT
- UPDATE
- DELETE
- DROP
- ALTER
- TRUNCATE

Only **SELECT** queries are executed.

---

# Workflow

1. User enters a Natural Language query.
2. Frontend sends request to FastAPI.
3. Gemini generates an optimized SQL query.
4. SQL Validator checks query safety.
5. PostgreSQL executes the query.
6. Gemini explains the SQL.
7. Results are returned to the frontend.

---

# Fallback Mechanism

If Gemini API is temporarily unavailable or the API quota is exceeded, the application automatically uses predefined SQL queries for common requests. This ensures uninterrupted functionality and demonstrates graceful degradation when external AI services are unavailable.

---

# Sample Queries

```
Show all customers

Show all customers from Nagpur

Show all customers from Mumbai

Show customer names

Show all orders

Show highest order

Show total orders

List customer emails

Show all cities
```

---

# Future Enhancements

- JOIN query support
- Aggregate SQL generation
- Authentication
- Query history
- Dashboard analytics
- Export results to CSV
- Docker deployment
- Multi-database support
- AI chat interface

---

# Author

**Dhananjay Moundekar**

B.Tech Artificial Intelligence

FastAPI | React | PostgreSQL | Python | Gemini API

---

# License

This project is developed for educational and academic purposes.
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")


def fallback_explanation(sql):

    sql = sql.upper()

    if "COUNT(" in sql:
        return "This query counts the total number of records."

    if "WHERE" in sql:
        return "This query filters records based on the specified condition."

    if "ORDER BY" in sql:
        return "This query sorts the results."

    if "LIMIT" in sql:
        return "This query returns only a limited number of rows."

    if "SELECT *" in sql:
        return "This query retrieves all columns from the table."

    return "This query retrieves data from the database."


def explain_query(sql_query):

    prompt = f"""
Explain this SQL query in simple English.

SQL:
{sql_query}

Maximum 40 words.
"""

    try:

        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception:

        return fallback_explanation(sql_query)
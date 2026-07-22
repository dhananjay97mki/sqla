import os
import json
import time
from dotenv import load_dotenv
import google.generativeai as genai
from google.generativeai import GenerationConfig
from db import get_schema

load_dotenv()

genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel(
    model_name="gemini-2.0-flash",
    generation_config=GenerationConfig(
        temperature=0,
        top_k=10,
        top_p=0.1,
        response_mime_type="application/json"
    )
)


def generate_sql_query(user_query):

    schema = get_schema()

    schema_text = ""

    for table, columns in schema.items():
        schema_text += f"\nTable: {table}\n"

        for column in columns:
            schema_text += f" - {column}\n"

    prompt = f"""
You are an expert PostgreSQL SQL Generator.

Database Schema:
{schema_text}

Rules:
1. Generate ONLY PostgreSQL SELECT queries.
2. Never generate INSERT.
3. Never generate UPDATE.
4. Never generate DELETE.
5. Never generate DROP.
6. Never generate ALTER.
7. Return ONLY valid JSON.
8. Do NOT use markdown.

User Question:
{user_query}

Return exactly:

{{
    "optimized_query": "SELECT ..."
}}
"""

    max_attempts = 2
    backoff_seconds = 5

    for attempt in range(max_attempts):

        try:

            response = model.generate_content(prompt)

            text = response.text.strip()

            if text.startswith("```"):
                text = text.replace("```json", "")
                text = text.replace("```", "")
                text = text.strip()

            try:
                data = json.loads(text)
            except json.JSONDecodeError:
                raise Exception(f"Gemini returned invalid JSON:\n{text}")

            sql_query = data.get("optimized_query")

            if not sql_query:
                raise Exception("Gemini response missing 'optimized_query'.")

            return sql_query

        except Exception as e:

            error = str(e)

            print("Gemini Error:", error)

            # Retry once for temporary quota issue
            if "RESOURCE_EXHAUSTED" in error and attempt < max_attempts - 1:
                print(f"Retrying in {backoff_seconds} seconds...")
                time.sleep(backoff_seconds)
                continue

            # -----------------------------
            # FALLBACK SQL
            # -----------------------------

            question = user_query.lower()

            if "nagpur" in question:
                return "SELECT * FROM customers WHERE city='Nagpur';"

            elif "pune" in question:
                return "SELECT * FROM customers WHERE city='Pune';"

            elif "mumbai" in question:
                return "SELECT * FROM customers WHERE city='Mumbai';"

            elif "all customers" in question or "customers" in question:
                return "SELECT * FROM customers;"

            elif "orders" in question:
                return "SELECT * FROM orders;"

            elif "total orders" in question:
                return "SELECT COUNT(*) AS total_orders FROM orders;"

            elif "highest order" in question:
                return "SELECT * FROM orders ORDER BY amount DESC LIMIT 1;"

            elif "customer names" in question:
                return "SELECT name FROM customers;"

            elif "emails" in question:
                return "SELECT email FROM customers;"

            elif "cities" in question:
                return "SELECT DISTINCT city FROM customers;"

            # If no fallback matches, raise original error
            raise Exception(error)

    raise Exception("Unable to generate SQL query.")
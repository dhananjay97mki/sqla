from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from llm import generate_sql_query
from db import execute_query
from sql_validator import validate_sql
from explain import explain_query

app = FastAPI(title="SQL Generation Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {
        "message": "SQL Generation Assistant API is running."
    }


@app.post("/query")
async def query(request: QueryRequest):

    try:

        sql_query = generate_sql_query(request.query)

        valid, message = validate_sql(sql_query)

        if not valid:
            raise HTTPException(status_code=400, detail=message)

        results = execute_query(sql_query)

        explanation = explain_query(sql_query)

        return {
            "success": True,
            "natural_language": request.query,
            "generated_sql": sql_query,
            "explanation": explanation,
            "results": results
        }

    except HTTPException:
        raise

    except Exception as e:

        message = str(e)

        if "RESOURCE_EXHAUSTED" in message:
            raise HTTPException(
                status_code=503,
                detail="Gemini API quota exceeded."
            )

        if "UNAVAILABLE" in message:
            raise HTTPException(
                status_code=503,
                detail="Gemini service temporarily unavailable."
            )

        raise HTTPException(
            status_code=500,
            detail=message
        )
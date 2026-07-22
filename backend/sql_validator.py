FORBIDDEN = [
    "DROP",
    "DELETE",
    "UPDATE",
    "ALTER",
    "TRUNCATE",
    "INSERT"
]

def validate_sql(sql):

    upper = sql.upper()

    for keyword in FORBIDDEN:

        if keyword in upper:
            return False,f"{keyword} statements are not allowed."

    if not upper.strip().startswith("SELECT"):
        return False,"Only SELECT queries are allowed."

    return True,"Valid SQL"
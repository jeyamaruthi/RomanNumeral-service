from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse

from app.roman import int_to_roman

app = FastAPI()

@app.get("/romannumeral")
def romannumeral(query: str = Query(default=None)):
    if query is None:
        return PlainTextResponse("Missing required parameter: query!", status_code=400)

    try:
        n = int(query)
    except Exception:
        return PlainTextResponse("Query must be an integer number", status_code=400)

    if n < 1 or n > 3999:
        return PlainTextResponse("Query must be in range 1-255", status_code=400)

    return {"input": str(n), "output": int_to_roman(n)}

from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse
from concurrent.futures import ThreadPoolExecutor

from app.roman import int_to_roman

app = FastAPI()


@app.get("/romannumeral")
def romannumeral(
    query: str | None = Query(default=None),
    min_val: int | None = Query(default=None, alias="min"),
    max_val: int | None = Query(default=None, alias="max"),
):
    # Reject mixed mode:
    if query is not None and (min_val is not None or max_val is not None):
        return PlainTextResponse(
            "Provide either ?query=INTEGER OR ?min=INTEGER&max=INTEGER (not both)",
            status_code=400,
        )
    # Mode selection
    if query is not None:
        mode = "single"
    elif min_val is not None and max_val is not None:
        mode = "range"
    else:
        return PlainTextResponse(
            "Provide either ?query=INTEGER or both ?min=INTEGER&max=INTEGER",
            status_code=400,
        )

    # --- Single mode ---
    if mode == "single":
        try:
            n = int(query)
        except Exception:
            return PlainTextResponse("Query must be an integer number", status_code=400)

        if n < 1 or n > 3999:
            return PlainTextResponse("Query must be in range 1-3999", status_code=400)

        return {"input": str(n), "output": int_to_roman(n)}

    # --- Range mode ---
    else:
        if min_val >= max_val:
            return PlainTextResponse("min shud be less than max", status_code=400)

        if min_val < 1 or max_val > 3999:
            return PlainTextResponse("min/max must be in range 1 to 3999", status_code=400)

        # generates in ascending order & preserves input order till zip method
        nums = range(min_val, max_val + 1)
        with ThreadPoolExecutor() as ex:
            outputs = list(ex.map(int_to_roman, nums))

        # non-parrallel method, in which python executes one after other.
        # results = [{"input": str(i), "output": int_to_roman(i)} for i in range(min,max+1)]

        conversions = [{"input": str(i), "output": out}
                       for i, out in zip(nums, outputs)]

        return {"conversions": conversions}

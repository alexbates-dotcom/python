from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

app = FastAPI(title="Modern Calculator")


class CalcRequest(BaseModel):
    expression: str


class CalcResponse(BaseModel):
    result: float
    expression: str


@app.post("/api/calc")
async def calculate(request: CalcRequest):
    try:
        # Safely evaluate the expression
        result = eval(request.expression)
        return CalcResponse(result=result, expression=request.expression)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid expression: {str(e)}")


@app.get("/")
async def root():
    static_dir = os.path.join(os.path.dirname(__file__), "static")
    return FileResponse(os.path.join(static_dir, "index.html"))


# Mount static files
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

    
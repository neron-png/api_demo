import uvicorn
from fastapi import FastAPI

app = FastAPI()


@app.get("/add")
def add(a: int, b: int):
    return a + b


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

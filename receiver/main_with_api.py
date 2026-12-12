import uvicorn
from fastapi import Body, FastAPI

app = FastAPI()


@app.get("/add")
def add(a: int, b: int):
    return a + b


@app.post("/write")
def write_file(filename = Body(), contents = Body()):

    with open(filename, "w+") as file:
        file.write(contents)

    return "created"


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get() -> str:
    return "olá, mundo!"

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/", description="Health check endpoint")
def health_check():
    return {"status": "Healthy"}



if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
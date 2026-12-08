from fastapi import FastAPI

app = FastAPI(title="MagaMatch")

@app.get("/health")
def health():
    return {"status": "ok"}
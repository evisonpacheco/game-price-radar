from fastapi import FastAPI

app = FastAPI(title="Game Price Radar")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status":"ok"}
from fastapi import FastAPI

app = FastAPI(
    title="Oracle AI",
    version="0.1.0",
    description="AI Quant Platform for Prediction Markets",
)


@app.get("/")
async def health():
    return {
        "status": "ok",
        "project": "Oracle AI",
        "version": "0.1.0",
    }
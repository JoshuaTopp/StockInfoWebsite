from fastapi import FastAPI
from app.routes import predict, options
from app.routes.predict import full_info

app = FastAPI(
    title="AI Trading API",
    description="A starter FastAPI project for AI-powered trading",
    version="0.1"
)
app.include_router(predict.router)
app.include_router(options.router)


def predict(symbol: str):
    result = full_info(symbol)
    return result



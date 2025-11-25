from fastapi import APIRouter
from app.utils.helpers import get_data, get_daily_stats

router = APIRouter(prefix="/predict", tags=["Prediction"])

@router.get("/{stock_symbol}")
def full_info(stock_symbol: str):
    # Get prediction data
    data = get_data(stock_symbol)
    if data.empty:
        return {"symbol": stock_symbol, "error": "No data found"}

    try:
        last_close = float(data["Close"].iloc[-1])
    except (KeyError, IndexError):
        last_close = 0.0

    predicted_price = round(last_close * 1.01, 2)

    # Get daily stats safely
    daily_stats = get_daily_stats(stock_symbol) or {}

    response = {
        "symbol": stock_symbol,
        "predicted_price": predicted_price,
        "daily_high": float(daily_stats.get("daily_high", 0)),
        "daily_low": float(daily_stats.get("daily_low", 0)),
        "total_volume": int(daily_stats.get("total_volume", 0)),
        "open_price": float(daily_stats.get("open_price", 0)),
        "52_week_high": float(daily_stats.get("52_week_high", 0)),
        "52_week_low": float(daily_stats.get("52_week_low", 0)),
    }

    return response
from fastapi import APIRouter
from app.utils.helpers import get_best_covered_call, place_option_order_placeholder

router = APIRouter(prefix="/predict/options", tags=["Options"])

@router.get("/{stock_symbol}")
def get_options(stock_symbol: str):
    """
    Returns the full option chain and the best covered call candidate.
    """
    result = get_best_covered_call(stock_symbol)
    return result

@router.post("/write/{stock_symbol}")
def write_option(stock_symbol: str, strike: float, expiry: str, action: str = "sell_to_open"):
    """
    Placeholder route for executing an option trade.
    Replace with real brokerage API later.
    """
    result = place_option_order_placeholder(stock_symbol, strike, expiry, action)
    return result
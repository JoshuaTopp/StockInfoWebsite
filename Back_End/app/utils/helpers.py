import yfinance as yf
import pandas as pd

def get_data(symbol: str, period: str = "1d", interval: str = "1m"): #-> pd.DataFrame:
    """Download stock data from Yahoo Finance."""
    data = yf.download(symbol, period=period, interval=interval, progress = False)
    return data.dropna()

def get_daily_stats(symbol: str):
    """
    Fetch 1-day intraday stock data and return
    the day's high, low, and total volume along with
    last close, open price, 52-week high, and 52-week low.
    """
    # Download 1 day of 1-minute interval data
    data = yf.download(symbol, period="1d", interval="1m", progress=False)
    data = data.dropna()

    if data.empty:
        return {"symbol": symbol, "error": "No data found"}

    daily_high = data["High"].max()
    daily_low = data["Low"].min()
    total_volume = int(data["Volume"].sum())
    last_close = round(data["Close"].iloc[-1], 2)
    open_price = round(data["Open"].iloc[0], 2)

    ticker = yf.Ticker(symbol)
    hist_52week = ticker.history(period="1y")
    if hist_52week.empty:
        week_52_high = None
        week_52_low = None
    else:
        week_52_high = round(hist_52week["High"].max(), 2)
        week_52_low = round(hist_52week["Low"].min(), 2)

    return {
        "symbol": symbol,
        "daily_high": round(daily_high, 2),
        "daily_low": round(daily_low, 2),
        "total_volume": total_volume,
        "last_close": last_close,
        "open_price": open_price,
        "52_week_high": week_52_high,
        "52_week_low": week_52_low
    }


def clean_data(data):
    """
    Placeholder helper function for preprocessing your data.
    Replace or expand as needed.
    """
    return data


def get_options_chain(symbol: str):
    """
    Placeholder: Fetch the option chain for a stock symbol.
    Uses yfinance for now. In production, replace with brokerage API.
    """
    try:
        ticker = yf.Ticker(symbol)
        expirations = ticker.options
        if not expirations:
            return {"symbol": symbol, "error": "No option expirations available"}

        all_calls = []

        for expiry in expirations[:3]:  # limit for speed; expand in production
            opt = ticker.option_chain(expiry)
            calls = opt.calls

            for _, row in calls.iterrows():
                all_calls.append({
                    "expiry": expiry,
                    "strike": float(row.get("strike", 0)),
                    "bid": float(row.get("bid", 0)),
                    "ask": float(row.get("ask", 0)),
                    "last_price": float(row.get("lastPrice", 0)),
                    "volume": int(row.get("volume", 0)),
                    "open_interest": int(row.get("openInterest", 0)),
                })

        return {"symbol": symbol, "calls": all_calls}
    except Exception as e:
        return {"symbol": symbol, "error": str(e)}


def score_option(call_data: dict, underlying_price: float):
    """
    Basic scoring placeholder for selecting covered call candidates.
    In production, replace with full probability, IV, and risk model.
    """
    strike = call_data.get("strike", 0)
    bid = call_data.get("bid", 0)
    ask = call_data.get("ask", 0)

    if strike <= 0 or (bid == 0 and ask == 0):
        return 0.0

    # Midpoint premium estimate
    premium = (bid + ask) / 2 if ask > 0 else bid

    # Simple heuristic score:
    # Out-of-the-money distance + premium size + liquidity
    otm_distance = (strike - underlying_price) / underlying_price
    liquidity = call_data.get("open_interest", 0)

    score = (premium * 0.6) + (otm_distance * 0.3) + (liquidity * 0.0001)
    return score


def get_best_covered_call(symbol: str):
    """
    Fetches option chain and returns the best call candidate
    based on placeholder scoring logic.
    """
    data = get_data(symbol)
    if data.empty:
        return {"symbol": symbol, "error": "No price data found"}

    underlying_price = float(data["Close"].iloc[-1])
    chain = get_options_chain(symbol)

    if "error" in chain:
        return chain

    calls = chain["calls"]
    if not calls:
        return {"symbol": symbol, "error": "No calls available"}

    best = None
    best_score = -999

    for call in calls:
        score = score_option(call, underlying_price)
        call["score"] = score
        if score > best_score:
            best = call
            best_score = score

    return {
        "symbol": symbol,
        "underlying_price": underlying_price,
        "best_call": best,
        "all_calls": calls
    }


def place_option_order_placeholder(symbol: str, strike: float, expiry: str, action: str):
    """
    Placeholder for brokerage order execution.
    Replace with Alpaca / Tradier / IBKR API calls.
    """
    return {
        "status": "placeholder",
        "message": f"Would execute {action} for {symbol} strike {strike} exp {expiry}"
    }
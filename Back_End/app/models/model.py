def dummy_prediction(stock_symbol: str):
    """
    A placeholder function for your AI model.
    Replace this with real ML model logic later.
    """
    if stock_symbol.lower() == "aapl":
        return "Buy"
    elif stock_symbol.lower() == "tsla":
        return "Sell"
    else:
        return "Hold"
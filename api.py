from fastapi import FastAPI
import yfinance as yf

app = FastAPI()

def rsi_signal(prices):
    gain = loss = 0
    for i in range(1, len(prices)):
        diff = prices[i] - prices[i-1]
        if diff > 0:
            gain += diff
        else:
            loss -= diff

    if loss == 0:
        return "BUY"

    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))

    if rsi < 30:
        return "BUY"
    elif rsi > 70:
        return "SELL"
    else:
        return "HOLD"

@app.get("/signal/{stock}")
def signal(stock: str):
    df = yf.download(stock, period="1d", interval="5m")
    closes = list(df["Close"])[-15:]
    return {
        "stock": stock,
        "signal": rsi_signal(closes)
    }

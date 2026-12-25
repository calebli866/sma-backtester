import yfinance as yf
import matplotlib.pyplot as plt

data = yf.download("SPY", start="2015-01-01", auto_adjust=True)
price = data["Close"]["SPY"]
average = price.rolling(200).mean()

daily = price.pct_change().fillna(0)
holding = (price > average).astype(int).shift(1).fillna(0)
trades = holding.diff().abs().fillna(0)
strategy = daily * holding - trades * 0.001
print("Number of trades:", int(trades.sum()))

plt.plot((1 + daily).cumprod(), label="Buy and hold")
plt.plot((1 + strategy).cumprod(), label="Strategy")
plt.legend()
plt.show()

for name, returns in [("Buy and hold", daily), ("Strategy", strategy)]:
    growth = (1 + returns.iloc[200:]).cumprod()
    drop = (growth / growth.cummax() - 1).min()
    print(name, "final value of $1:", round(growth.iloc[-1], 2))
    print(name, "biggest drop:", f"{drop:.1%}")
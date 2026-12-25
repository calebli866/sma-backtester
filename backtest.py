import yfinance as yf
import matplotlib.pyplot as plt

data = yf.download("SPY", start="2015-01-01", auto_adjust=True)
price = data["Close"]["SPY"]
average = price.rolling(200).mean()

plt.plot(price, label="SPY price")
plt.plot(average, label="200-day average")
plt.legend()
plt.show()
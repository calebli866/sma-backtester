# SPY 200-Day Moving Average Backtest

I built this to test a super common rule you hear about in finance: **buy SPY when it's above its 200-day moving average, and sit in cash when it's below.** The idea is simple: dodge the big crashes without giving up too much upside.

## What happened

I ran it on SPY data from 2015 onward (using adjusted close prices) and charged myself **0.1% per trade** to account for trading costs and slippage. Here's how $1 performed after the first 200 days:

| | Final value of $1 | Biggest drop | Trades |
| :--- | :---: | :---: | :---: |
| **Buy and hold** | $4.37 | -33.7% | — |
| **200-day MA strategy** | $2.75 | -21.6% | 65 |

It worked at cutting the pain: my worst drawdown went from **-33.7% to -21.6%**. But it ended **$1.62 behind per dollar invested**. Trading costs explain only a small part of that. The likely main reason is time spent in cash while SPY rose, though I haven't tested that directly.

## How the script works

- Downloads `SPY` prices from `2015-01-01` using `yfinance` with `auto_adjust=True`.
- Calculates the 200-day rolling average of the closing price.
- Shifts the signal by 1 day (`shift(1)`), so the strategy only acts on information from the day before.
- Subtracts 0.1% every time the position switches between cash and invested.
- Plots the growth of both approaches and prints final value and max drawdown, starting after the 200-day warmup.

## Limitations

- Tests one fund, one period and one average length.
- Cash earns no interest, and taxes are ignored.
- Trading costs of 0.1% are an assumption.
- Results are as of December 2026 and will change as new data is added.

## Running it

```bash
python3 -m pip install yfinance matplotlib
python3 backtest.py
```

*Built with help from Claude while learning Python.*
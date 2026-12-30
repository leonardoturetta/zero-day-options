"""Download and read daily prices from Yahoo Finance's public chart feed."""
import json
import pathlib
import urllib.request

import pandas as pd

DATA = pathlib.Path("data")
END = 1798588800  # 30 December 2026, so a rerun uses the same days
AGENT = {"User-Agent": "Mozilla/5.0"}


def get(url, path):
    DATA.mkdir(exist_ok=True)
    request = urllib.request.Request(url, headers=AGENT)
    with urllib.request.urlopen(request, timeout=60) as reply:
        (DATA / path).write_bytes(reply.read())
    print("saved", path)


def fetch(symbol, name, interval="1d"):
    span = "range=730d" if interval == "1h" else f"period1=0&period2={END}"
    get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?{span}&interval={interval}", f"{name}.json")


def load(name, daily=True):
    result = json.loads((DATA / f"{name}.json").read_text())["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]
    index = pd.to_datetime(result["timestamp"], unit="s", utc=True).tz_convert(result["meta"]["exchangeTimezoneName"])
    frame = pd.DataFrame({k: quote[k] for k in ("open", "high", "low", "close", "volume")}, index=index)
    if daily:
        frame["adj"] = result["indicators"]["adjclose"][0]["adjclose"]
        frame.index = pd.to_datetime(frame.index.strftime("%Y-%m-%d"))
        frame = frame[~frame.index.duplicated()]
    return frame.dropna(subset=["close"])

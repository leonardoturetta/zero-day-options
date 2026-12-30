"""Download the prices this study needs into data/."""
from concurrent.futures import ThreadPoolExecutor

from yahoo import fetch

if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda s: fetch(s, s), ("SPY", "MDY", "IWM")))

# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from datetime import datetime


def log(message: str) -> None:
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S} {message}", flush=True)

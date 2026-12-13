"""Hourly Beijing PM2.5 and weather, 2010-2014."""
from pathlib import Path

import pandas as pd

URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pollution.csv"
CACHE = Path(__file__).resolve().parents[1] / "data" / "pollution.csv"
WINDS = ["NE", "NW", "SE", "cv"]
FEATURES = (["pm25", "pm25_1h_ago", "pm25_2h_ago", "pm25_24h_ago", "pm25_mean_24h",
             "DEWP", "TEMP", "PRES", "Iws", "Is", "Ir", "hour", "month"]
            + [f"wind_{w}" for w in WINDS])


def load_raw() -> pd.DataFrame:
    if not CACHE.exists():
        CACHE.parent.mkdir(exist_ok=True)
        pd.read_csv(URL).to_csv(CACHE, index=False)
    df = pd.read_csv(CACHE)
    df["time"] = pd.to_datetime(df[["year", "month", "day", "hour"]])
    return df


def build() -> pd.DataFrame:
    """Features known at hour t, target = PM2.5 at hour t+1."""
    d = load_raw().sort_values("time").reset_index(drop=True)
    d["pm25"] = d["pm2.5"]
    for n in (1, 2, 24):
        d[f"pm25_{n}h_ago"] = d["pm25"].shift(n)
    d["pm25_mean_24h"] = d["pm25"].rolling(24, min_periods=12).mean()
    for w in WINDS:
        d[f"wind_{w}"] = (d["cbwd"] == w).astype(int)
    d["target"] = d["pm25"].shift(-1)
    return d.dropna(subset=FEATURES + ["target"]).reset_index(drop=True)

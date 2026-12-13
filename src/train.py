"""Forecast next-hour PM2.5: train on 2010-2013, test on 2014.

Run from the project root:  python -m src.train
"""
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit, cross_val_score

from .data import FEATURES, build


def candidates() -> dict:
    return {
        "Ridge": Ridge(),
        "Random Forest": RandomForestRegressor(n_estimators=60, min_samples_leaf=5,
                                               n_jobs=-1, random_state=42),
        "Gradient Boosting": HistGradientBoostingRegressor(learning_rate=0.05, random_state=42),
    }


def train() -> tuple:
    d = build()
    past, future = d[d["time"].dt.year < 2014], d[d["time"].dt.year == 2014]
    cv = TimeSeriesSplit(n_splits=4)
    mae = {name: float(-cross_val_score(m, past[FEATURES], past["target"], cv=cv,
                                        scoring="neg_mean_absolute_error").mean())
           for name, m in candidates().items()}
    best = min(mae, key=mae.get)
    model = candidates()[best].fit(past[FEATURES], past["target"])
    pred = model.predict(future[FEATURES])
    report = {
        "best_model": best,
        "cv_mae": mae,
        "test_mae": mean_absolute_error(future["target"], pred),
        "test_rmse": float(mean_squared_error(future["target"], pred) ** 0.5),
        "test_r2": r2_score(future["target"], pred),
        # baseline: "next hour will be the same as this hour"
        "baseline_mae": mean_absolute_error(future["target"], future["pm25"]),
        "test_hours": len(future),
    }
    return model, future.assign(predicted=pred), report


def main() -> None:
    print(train()[2])


if __name__ == "__main__":
    main()

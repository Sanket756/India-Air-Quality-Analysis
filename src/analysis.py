"""Reproducible analysis pipeline for India's city-day air-quality dataset.

Expected input: data/city_day.csv (Kaggle: Air Quality Data in India, Rohan Rao).
Run from project root: python src/analysis.py
All findings and charts are calculated from the supplied CSV at runtime.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "city_day.csv"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"


def load_data(path: Path = DATA) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\nDownload city_day.csv from "
            "https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india "
            "and save it as data/city_day.csv."
        )
    df = pd.read_csv(path)
    required = {"City", "Date", "AQI"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["AQI"] = pd.to_numeric(df["AQI"], errors="coerce")
    return df


def add_season(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    month = result["Date"].dt.month
    result["Season"] = "Unknown"
    result.loc[month.isin([12, 1, 2]), "Season"] = "Winter"
    result.loc[month.isin([3, 4, 5]), "Season"] = "Summer"
    result.loc[month.isin([6, 7, 8, 9]), "Season"] = "Monsoon"
    result.loc[month.isin([10, 11]), "Season"] = "Post-monsoon"
    return result


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    df = add_season(load_data())

    overview = pd.DataFrame({
        "metric": ["rows", "columns", "cities", "date_start", "date_end", "valid_aqi_rows", "duplicate_rows"],
        "value": [len(df), len(df.columns), df["City"].nunique(),
                  df["Date"].min(), df["Date"].max(), df["AQI"].notna().sum(),
                  df.duplicated().sum()]
    })
    overview.to_csv(OUT / "dataset_overview.csv", index=False)
    df.isna().sum().rename("missing_count").to_csv(OUT / "missing_values.csv")

    valid = df.dropna(subset=["AQI", "City", "Date"]).copy()
    city = (valid.groupby("City").agg(avg_aqi=("AQI", "mean"), median_aqi=("AQI", "median"),
            records=("AQI", "size"), max_aqi=("AQI", "max"))
            .sort_values("avg_aqi", ascending=False).reset_index())
    city.to_csv(OUT / "city_aqi_summary.csv", index=False)

    season_order = ["Winter", "Summer", "Monsoon", "Post-monsoon"]
    seasonal = (valid.groupby("Season").agg(avg_aqi=("AQI", "mean"), median_aqi=("AQI", "median"),
                records=("AQI", "size"))
                .reindex(season_order).dropna(how="all").reset_index())
    seasonal.to_csv(OUT / "seasonal_aqi_summary.csv", index=False)

    monthly = (valid.assign(Month=valid["Date"].dt.to_period("M").astype(str))
               .groupby("Month", as_index=False).agg(avg_aqi=("AQI", "mean"), records=("AQI", "size")))
    monthly.to_csv(OUT / "monthly_aqi_summary.csv", index=False)

    if "AQI_Bucket" in valid.columns:
        valid["AQI_Bucket"].value_counts(dropna=False).rename_axis("AQI_Bucket").reset_index(name="records").to_csv(OUT / "aqi_bucket_counts.csv", index=False)

    top = city.head(10).sort_values("avg_aqi")
    plt.figure(figsize=(10, 6))
    plt.barh(top["City"], top["avg_aqi"])
    plt.xlabel("Average AQI")
    plt.title("10 cities with highest average AQI (valid AQI records)")
    plt.tight_layout()
    plt.savefig(CHARTS / "highest_avg_aqi_cities.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    plt.bar(seasonal["Season"], seasonal["avg_aqi"])
    plt.ylabel("Average AQI")
    plt.title("Average AQI by season")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(CHARTS / "seasonal_average_aqi.png", dpi=160)
    plt.close()

    plt.figure(figsize=(12, 5))
    plt.plot(monthly["Month"], monthly["avg_aqi"], marker="o", linewidth=1)
    plt.ylabel("Average AQI")
    plt.title("Monthly average AQI trend")
    plt.xticks(rotation=75)
    plt.tight_layout()
    plt.savefig(CHARTS / "monthly_aqi_trend.png", dpi=160)
    plt.close()

    print(f"Analysis complete. Input rows: {len(df):,}; cities: {df['City'].nunique()}; valid AQI rows: {len(valid):,}")
    print(f"Outputs saved under: {OUT}")
    print("Interpret findings with coverage and missing-data limitations; this historical dataset is not live AQI.")


if __name__ == "__main__":
    run()

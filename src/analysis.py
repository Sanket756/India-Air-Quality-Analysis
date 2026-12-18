"""India Air Quality Analysis (2015-2020). Run from repository root."""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

REQUIRED={"City","Date","AQI"}

def load_data(path: Path) -> pd.DataFrame:
    df=pd.read_csv(path)
    missing=REQUIRED-set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    df["Date"]=pd.to_datetime(df["Date"],errors="coerce")
    df["AQI"]=pd.to_numeric(df["AQI"],errors="coerce")
    df["Year"]=df["Date"].dt.year
    df["Month"]=df["Date"].dt.month
    df["Month_Name"]=df["Date"].dt.strftime("%b")
    df["Season"]=np.select(
        [df["Date"].dt.month.isin([12,1,2]),df["Date"].dt.month.isin([3,4,5]),
         df["Date"].dt.month.isin([6,7,8,9]),df["Date"].dt.month.isin([10,11])],
        ["Winter","Summer","Monsoon","Post-monsoon"],default="Unknown")
    return df

def analyse(df: pd.DataFrame, output: Path) -> dict:
    reports,charts=output/"reports",output/"charts"
    reports.mkdir(parents=True,exist_ok=True); charts.mkdir(parents=True,exist_ok=True)
    df.to_csv(reports/"air_quality_cleaned.csv",index=False)
    city=(df.groupby("City",as_index=False).agg(avg_aqi=("AQI","mean"),
        median_aqi=("AQI","median"),max_aqi=("AQI","max"),records=("AQI","count"))
        .sort_values("avg_aqi",ascending=False))
    city.to_csv(reports/"city_aqi_summary.csv",index=False)
    season=df.groupby("Season",as_index=False).agg(avg_aqi=("AQI","mean"),records=("AQI","count"))
    season.to_csv(reports/"seasonal_aqi_summary.csv",index=False)
    monthly=(df.groupby(["Year","Month","Month_Name"],as_index=False)
        .agg(avg_aqi=("AQI","mean"),records=("AQI","count")))
    monthly.to_csv(reports/"monthly_aqi_trend.csv",index=False)
    if "AQI_Bucket" in df:
        df["AQI_Bucket"].value_counts(dropna=False).rename_axis("AQI_Bucket").reset_index(
            name="records").to_csv(reports/"aqi_bucket_distribution.csv",index=False)
    missing=df.isna().sum().rename_axis("column").reset_index(name="missing_values")
    missing["missing_percent"]=(missing["missing_values"]/len(df)*100).round(2)
    missing.to_csv(reports/"missing_value_report.csv",index=False)
    top=city.dropna(subset=["avg_aqi"]).head(10).sort_values("avg_aqi")
    plt.figure(figsize=(10,6)); plt.barh(top["City"],top["avg_aqi"])
    plt.xlabel("Average AQI"); plt.title("10 Cities with Highest Average AQI")
    plt.tight_layout(); plt.savefig(charts/"highest_avg_aqi_cities.png",dpi=160); plt.close()
    plt.figure(figsize=(8,5)); plt.bar(season["Season"],season["avg_aqi"])
    plt.ylabel("Average AQI"); plt.title("Average AQI by Season")
    plt.tight_layout(); plt.savefig(charts/"seasonal_average_aqi.png",dpi=160); plt.close()
    dates=pd.to_datetime(monthly.assign(day=1)[["Year","Month","day"]])
    plt.figure(figsize=(11,5)); plt.plot(dates,monthly["avg_aqi"],marker="o",markersize=2)
    plt.ylabel("Average AQI"); plt.title("Monthly Average AQI Trend")
    plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(charts/"monthly_aqi_trend.png",dpi=160); plt.close()
    result={"records":int(len(df)),"cities":int(df["City"].nunique()),
      "start_date":str(df["Date"].min().date()),"end_date":str(df["Date"].max().date()),
      "duplicate_rows":int(df.duplicated().sum()),
      "aqi_available_records":int(df["AQI"].notna().sum()),
      "overall_mean_aqi":round(float(df["AQI"].mean()),2),
      "highest_avg_aqi_city":str(city.iloc[0]["City"]),
      "highest_avg_aqi":round(float(city.iloc[0]["avg_aqi"]),2)}
    pd.DataFrame([result]).to_csv(reports/"project_summary.csv",index=False)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",type=Path,default=Path("data/city_day.csv"))
    parser.add_argument("--output",type=Path,default=Path("outputs"))
    args=parser.parse_args()
    if not args.input.exists():
        raise FileNotFoundError(f"Dataset not found: {args.input}. Download city_day.csv into data/.")
    print(analyse(load_data(args.input),args.output))

if __name__=="__main__":
    main()

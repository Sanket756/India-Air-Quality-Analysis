# India Air Quality Analysis (2015–2020)

A reproducible data analytics project exploring daily air-quality measurements across Indian cities using Python, Pandas, NumPy, Matplotlib, SQL and Excel-ready reports.

## Dataset
Download **Air Quality Data in India (2015–2020)** by Rohan Rao:
https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india

Place `city_day.csv` in `data/`. The raw dataset is not committed to Git; `.gitignore` excludes it.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py --input data/city_day.csv --output outputs
pytest -q
```

## Verified dataset profile
The supplied source file contains **29,531 rows**, **16 columns**, and **26 cities**, covering **2015-01-01 to 2020-07-01**. It has **0 exact duplicate rows**. AQI is populated for **24,850 rows**; missing values are documented, not silently imputed.

## Findings computed from the supplied dataset
- Overall mean AQI across non-null AQI records: **166.46**.
- Ahmedabad has the highest city-level mean AQI in this dataset: **452.12**.
- Detailed AQI category counts and pollutant missingness are in the generated reports.

These are descriptive statistics for this historical dataset, not current/live AQI or causal conclusions.

## Generated outputs
- `outputs/reports/air_quality_cleaned.csv`
- `outputs/reports/city_aqi_summary.csv`
- `outputs/reports/seasonal_aqi_summary.csv`
- `outputs/reports/monthly_aqi_trend.csv`
- `outputs/reports/aqi_bucket_distribution.csv`
- `outputs/reports/missing_value_report.csv`
- `outputs/reports/project_summary.csv`
- `outputs/charts/*.png`

## Power BI
Import the generated CSV reports into Power BI. Suggested pages: Overview KPIs; city comparison; monthly and seasonal trends; AQI category distribution and data quality. Suggested slicers: City, Year, Season and AQI_Bucket.

## Limitations
- Historical data ends July 2020; it is not live/current air quality.
- Several pollutant columns have missing values. Review the missing-value report before pollutant-specific conclusions.
- City averages can be affected by unequal observation counts; consider the `records` column.

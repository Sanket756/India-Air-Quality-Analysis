# India Air Quality Analysis (2015–2020)

A reproducible exploratory data analysis project using Python, Pandas, Matplotlib and PostgreSQL-compatible SQL. The project compares historical city-level air-quality observations and explores seasonal and monthly AQI patterns.

## Dataset
Download **Air Quality Data in India (2015–2020)** by Rohan Rao from [Kaggle](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india). Place the `city_day.csv` file at `data/city_day.csv` (create the `data` folder if needed). The raw dataset is not bundled in this starter package.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py
```

Generated tables and charts are written to `outputs/`. The script calculates all metrics from the CSV at runtime; it does not hardcode findings.

## Project structure
```text
India-Air-Quality-Analysis/
├── data/                         # Put city_day.csv here (not included)
├── outputs/                      # Generated CSV summaries and charts
├── src/analysis.py               # Main reproducible analysis pipeline
├── sql/analysis_queries.sql      # PostgreSQL analytical queries
├── requirements.txt
└── README.md
```

## Analysis questions
- Which cities have the highest average AQI, and how many valid observations support each average?
- How does average AQI differ across Winter, Summer, Monsoon and Post-monsoon?
- What does the monthly AQI trend look like across the dataset period?
- How much data is missing, and how many duplicate rows are present?

## Important limitations
- This is a historical dataset ending in 2020, not a live AQI feed.
- Missing AQI values are excluded from AQI averages, not treated as zero.
- City comparisons can be affected by unequal observation coverage.
- Seasonal averages are descriptive and do not establish causation.

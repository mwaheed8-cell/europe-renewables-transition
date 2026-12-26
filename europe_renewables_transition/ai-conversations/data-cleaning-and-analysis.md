# Data Cleaning and Analysis

## 1. Original Data

The project uses the World Bank World Development Indicators dataset for renewable energy consumption as a percentage of total final energy consumption (indicator EG.FEC.RNEW.ZS).

The original data file is stored in the `raw` folder.

## 2. Data Cleaning

The dataset was restricted to the 27 European Union Member States and the selected comparison years, 2000 and 2021.

The following checks and preparations were undertaken:

- Country names were retained as labels.
- Renewable energy values were treated as percentages.
- The 2000 and 2021 observations were compared for each country.
- Missing or invalid values should be checked against the original source before analysis.

## 3. Data Transformation

A new variable called `change_percentage_points` was calculated:

2021 renewable share minus 2000 renewable share.

A second variable, `relative_change_pct`, was calculated to express the change relative to the 2000 value. It is not calculated where the starting value is zero.

The Python script `src/analyze.py` produces two transformed datasets:

- `transformation/eu27_ranked_2021.csv`
- `transformation/eu27_change_ranked.csv`

## 4. Analysis

Countries were ranked by their 2021 renewable energy shares and by their percentage-point increases between 2000 and 2021.

The analysis found that Sweden had the highest 2021 share (57.8%), while Malta had the lowest (9.2%). Denmark recorded the largest increase, approximately 28.8 percentage points.

## 5. Reproducibility

The Python analysis script is stored in `src/analyze.py`.

It uses pandas for data handling and Matplotlib for chart production. The script reads the raw dataset and writes the transformed datasets and charts into the project folders.

The script requires pandas and Matplotlib to be installed in the Python environment.

## 6. Limitations

The comparison uses two selected years rather than a complete annual time series. It therefore shows the difference between 2000 and 2021, but does not explain the year-by-year path or the causes of the changes.

The findings are descriptive and do not establish causal relationships.

# Project Research and Data

## Project

Europe Renewable Energy Transition (2000–2021)

## Research Discussion

The project investigates how renewable energy consumption changed across the 27 European Union Member States between 2000 and 2021.

The research focused on three questions:

1. Which EU countries had the highest and lowest renewable energy shares in 2021?
2. Which countries experienced the largest increases between 2000 and 2021?
3. Did all 27 EU countries increase their renewable energy shares during this period?

The project uses a comparative approach, examining both the 2021 country rankings and changes over time.

## Data Sources

The main data source is the World Bank World Development Indicators (WDI), Table 3.13, using indicator EG.FEC.RNEW.ZS.

The indicator measures renewable energy consumption as a percentage of total final energy consumption. The underlying source is the International Energy Agency (IEA).

The original dataset is stored in:

`raw/eu27_renewable_energy_share_2000_2021.csv`

The data covers the 27 EU Member States and the years 2000 and 2021.

## Key Findings

- Sweden had the highest renewable energy share in 2021, at 57.8%.
- Malta had the lowest share in 2021, at 9.2%.
- Denmark recorded the largest increase, approximately 28.8 percentage points.
- All 27 EU Member States increased their renewable energy shares between 2000 and 2021.
- Slovenia recorded the smallest increase, approximately 4.7 percentage points.

These findings describe the selected historical period and should not be interpreted as current 2026 figures.

## Outcomes

The research resulted in:

- A cleaned and organised dataset.
- A reproducible Python analysis script in `src/analyze.py`.
- Two transformed datasets in the `transformation` folder.
- Visualisations created using Matplotlib and LibreOffice Calc.
- A final project report in `project-work.pdf`.

The project documents the data source, transformations, visualisation methods, licensing considerations and limitations.

The findings and calculations should be checked against the original source data before final submission.

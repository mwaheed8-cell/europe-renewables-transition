# Europe's renewable transition: 27 countries, 21 years

**Author:** Muhammad Raffay Waheed  
**Student ID:** 28483  
**University email:** m.waheed8@campus.unimib.it  
**GitHub account:** [mwaheed8-cell](https://github.com/mwaheed8-cell)  

This repository contains the raw values transcribed from the World Bank's *World Development Indicators*, Table 3.13, the cleaning/analysis outputs, chart files, and project PDF (draft).

## Reproduce the project
1. Install Python 3.10+ and the packages `pandas`, `numpy`, `matplotlib`, `openpyxl`.
2. Run `python src/analyze.py` to rebuild the cleaned CSVs and Matplotlib charts.
3. Open `charts/chart2_top10_gains_calc.xlsx` in LibreOffice Calc and refresh/render its chart. The submitted PDF uses a chart rendered by LibreOffice Calc (charting tool 2).
4. The raw values are retained in `raw/eu27_renewable_energy_share_2000_2021.csv`.

## Data source and extraction
- World Bank, *World Development Indicators*, Table 3.13, “Sustainable energy for all”: https://wdi.worldbank.org/table/3.13
- Indicator: EG.FEC.RNEW.ZS, “Renewable energy consumption (% of total final energy consumption)”: https://data.worldbank.org/indicator/EG.FEC.RNEW.ZS
- Indicator metadata and license: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/EG.FEC.RNEW.ZS
- Underlying source identified in World Bank metadata: International Energy Agency (IEA), Energy Statistics Data Browser: https://www.iea.org/data-and-statistics/data-tools/energy-statistics-data-browser
- IEA terms: https://www.iea.org/terms
- World Bank dataset terms: https://www.worldbank.org/ext/en/legal/terms-conditions/datasets
- World Bank summary terms: https://data.worldbank.org/summary-terms-of-use

The World Bank indicator metadata states CC BY 4.0; the IEA Energy Statistics Data Browser page also states CC BY 4.0. The IEA is identified as the underlying source. Attribution is provided in the PDF and here. Check the live source metadata and terms again before public submission, because source terms and datasets can change.

## What is in the files
- `raw/`: 27-country values for 2000 and 2021, transcribed from Table 3.13.
- `transformations/`: ranked and change-ranked tables.
- `charts/`: chart data, Matplotlib PNGs, and the LibreOffice Calc workbook/PDF/PNG.
- `src/analyze.py`: transformation and chart-generation script.
- `exercises/`: cleaning report, tool tests, accessibility check, and exercise evidence notes.
- `project-work.pdf`: final draft PDF.

## Method
For each country: change (percentage points) = 2021 share − 2000 share. Country ranking uses 2021 share. The cross-country mean is an unweighted arithmetic mean of the 27 national percentages, not a population-weighted EU aggregate.

## Limitations
The table is a fixed historical snapshot, not the latest available annual data. Values are rounded to one decimal place. “Renewable energy consumption” covers total final energy consumption, not electricity alone. It does not show absolute energy quantities, emissions, energy imports, affordability, or the distribution of renewable energy within each country. The unweighted EU-27 mean is descriptive only and is not the official EU aggregate.

## Licence
Project charts and text: CC BY 4.0, subject to attribution of the underlying source and any applicable source terms.


## GitHub publication — finish this step before submission
1. Sign in to GitHub as `mwaheed8-cell`.
2. Create a **new public repository** named `europe-renewables-transition`.
3. Do not initialise it with a README, licence or `.gitignore`.
4. Upload the contents of this folder, keeping the folder structure.
5. Verify this proposed URL in a private/incognito browser window after publishing:
   https://github.com/mwaheed8-cell/europe-renewables-transition

The URL above is proposed; it is not yet verified as an existing repository.

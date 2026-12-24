# Exercise 4 — Quality assessment and cleaning report

## Dataset
World Bank WDI Table 3.13, indicator EG.FEC.RNEW.ZS. The table contains 2000 and 2021 renewable-energy-consumption shares for the 27 EU Member States used here.

## Quality observations
- Unit: percentage of total final energy consumption.
- Frequency: annual indicator, but this project extracts only two reference years (2000 and 2021).
- The published table rounds values to one decimal place.
- Country coverage in this extraction: 27 EU Member States; 27 rows.
- Missing values among the 27 selected countries in the two selected year columns: 0.
- The table is a historical snapshot; it should not be presented as the latest available 2026 data.
- The measure is renewable energy consumption in total final energy use, not renewable electricity output.

## Cleaning and validation
- Country labels were standardised to consistent English spellings; “Slovak Republic” in the source is represented as “Slovakia” in the project.
- Values were stored as numeric percentages.
- Change was calculated as 2021 minus 2000 in percentage points.
- The zero baseline for Malta in 2000 means relative percentage change is undefined; it is retained as blank rather than infinity.
- Validation: 27/27 country rows present; 27/27 values present for both years; all 27 changes are positive.
- The unweighted mean of the 27 countries is 12.64% in 2000 and 24.76% in 2021. This is not an official EU-weighted aggregate.

## Issues and limitations
The source table gives rounded values and the selected country set is EU-27. It excludes EFTA and candidate countries. The table does not provide country-level explanatory variables such as energy prices, climate, industrial structure, or policy timing.

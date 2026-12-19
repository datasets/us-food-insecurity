13.7% of US households were food insecure at some time in 2024, the highest share since 2014, up from a low of 10.2% in 2021. In 5.4% of households food security was very low: someone ate less or skipped meals because there was not enough money for food. This dataset gives the share of households that were food insecure each year since 2001, and by household type for 2023 and 2024, from the USDA Economic Research Service.

## What stands out

- **Food insecurity has risen sharply since 2021**, from 10.2% of households in 2021 to 12.8% in 2022 and 13.7% in 2024, close to the levels after the 2008 recession (14.9% in 2011).
- **More than a third of single mothers' households were food insecure in 2024** (36.8%), against 10.9% of married couples with children.
- **Black and Hispanic households were at least twice as likely as non-Hispanic white households to be food insecure** (24.4% for non-Hispanic Black and 20.2% for Hispanic households, against 10.1%).

## Data

- `data/trends.csv`: one row per year, 2001 to 2024: the share of US households that were food insecure (low or very low food security) and the share with very low food security.
- `data/by-household-type.csv`: the share of food insecure households in 2023 and 2024 by household composition, race and ethnicity of the household reference person, income relative to the poverty line, area and region, with the change and whether ERS judged it statistically significant.

These are survey estimates from the Food Security Supplement of the Current Population Survey, taken each December about the previous 12 months. "Food insecure" means that at some time in the year the household was uncertain of having, or unable to get, enough food for everyone because it lacked money or other resources. In ERS's table the household-composition groups after "With children < 18 years" (married couples, single mothers, single fathers) are households with children. None of the 2023-to-2024 changes by household type are statistically significant at ERS's 90% confidence level. ERS's annual report has more detail, including counts and earlier years.

## Source and licence

USDA Economic Research Service, [Food Security in the U.S.](https://www.ers.usda.gov/topics/food-nutrition-assistance/food-security-in-the-us/): chart data on [trends in food insecurity](https://www.ers.usda.gov/media/6990/trends.xlsx) and [food insecurity by household type, 2023 and 2024](https://www.ers.usda.gov/media/6987/insecurity.xlsx) (kept in `archive/`). A work of the US federal government, in the public domain in the US; this package is also dedicated to the public domain. Please credit the USDA Economic Research Service.

## Upkeep

Frozen snapshot of the 2024 figures, built on 19 December 2026. The workbooks' addresses change with each release; adding a year means saving the new chart data in `archive/` and running `python3 scripts/build.py` (it needs openpyxl).

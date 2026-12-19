The world's maternal mortality ratio fell by 40% between 2000 and 2023, from 328 to 197 deaths per 100,000 live births, but in WHO's African region women still die in pregnancy and childbirth at 40 times the rate in Europe. This dataset gives maternal deaths per 100,000 live births for 195 countries and areas, the six WHO regions and the world, every year since 1985, with uncertainty ranges: the UN inter-agency estimates published by the World Health Organization.

Updated quarterly from WHO; new rounds of estimates come every two to three years (see Upkeep).

## What stands out

- **Down by 40% since 2000.** The world ratio fell from 328 in 2000 to 197 in 2023 (and from about 460 in 1985, on the older estimates described below).
- **It rose during the COVID-19 pandemic.** The world ratio went from 207 in 2019 to 242 in 2021, then back to 203 in 2022.
- **The gap is vast.** In 2023 the ratio was 442 in WHO's African region and 11 in Europe. Nigeria's 990 is about 120 times the UK's 8.
- **The US went the other way.** Its ratio rose from 12 in 2000 to 17 in 2023, after a peak of 31 in 2021.

## Data

### data/maternal-mortality.csv

One row per country or area and year, 1985-2023 (7,605 rows, 195 countries and areas): `country_code` (ISO 3166-1 alpha-3), `country`, `who_region`, `year`, `mmr` (maternal deaths per 100,000 live births) and `mmr_low`, `mmr_high` (the 80% uncertainty interval).

### data/regions.csv

The same for the six WHO regions and the world (`WORLD`), 1985-2023 (273 rows).

Values are WHO's, rounded to one decimal.

## Caveats

- **These are modelled estimates.** Many countries do not register every maternal death, so the UN group (WHO, UNICEF, UNFPA, the World Bank and UN DESA) estimates them from registration, surveys and censuses. Ranges are wide where data are thin: Nigeria's 2023 range is 720 to 1,540.
- **1985-1999 are less certain.** WHO's Global Health Observatory serves estimates from 1985, but the 2025 report and WHO's headline figures cover 2000-2023, and the earlier years rest on thinner data.
- **Each round revises the whole series.** Compare years within this dataset, not with figures from earlier rounds.
- **WHO regions are not continents.** Egypt, Libya, Morocco, Sudan and Tunisia are in the Eastern Mediterranean region, not Africa.

## Source and licence

Source: World Health Organization, Global Health Observatory, indicator MDG_0000000026, "Maternal mortality ratio (per 100 000 live births)", estimates by WHO, UNICEF, UNFPA, World Bank Group and UNDESA/Population Division (MMEIG), published 10 April 2025, from the GHO OData API (https://ghoapi.azureedge.net/api/MDG_0000000026), retrieved 19 December 2026. `archive/` holds the downloads and `sources.json` (URLs, sizes, sha256).

Licence: WHO's data terms and conditions (https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions) grant a royalty-free, worldwide, non-exclusive licence to use, reproduce and extract the data in other products for public health purposes, with attribution; the data may not be used for or in conjunction with the promotion of a commercial enterprise. The package carries the CC-BY-4.0 label with WHO's terms in its title. Credit: World Health Organization, Global Health Observatory, Maternal mortality ratio, accessed 19 December 2026.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) queries the GHO API on the 5th of each quarter and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the indicator changes or a country has no name. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.

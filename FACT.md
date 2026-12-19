# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/regions.csv'))); c=list(csv.DictReader(open('data/maternal-mortality.csv')))
v=lambda rows,k,y,f='mmr': next(float(x[f]) for x in rows if (x.get('region_code') or x.get('country_code'))==k and x['year']==str(y))
print({y:v(r,'WORLD',y) for y in (1985,2000,2019,2020,2021,2022,2023)}, 1-v(r,'WORLD',2023)/v(r,'WORLD',2000), 1-v(r,'WORLD',2023)/v(r,'WORLD',1985))
print('AFR',v(r,'AFR',2023),'EUR',v(r,'EUR',2023),v(r,'AFR',2023)/v(r,'EUR',2023))
print('NGA',v(c,'NGA',2023),v(c,'NGA',2023,'mmr_low'),v(c,'NGA',2023,'mmr_high'),'GBR',v(c,'GBR',2023),v(c,'NGA',2023)/v(c,'GBR',2023))
print('USA',v(c,'USA',2000),v(c,'USA',2021),v(c,'USA',2023))
print(len(c),len({x['country_code'] for x in c}),len(r))
PY
```

Expected: world 1985 460.4, 2000 327.6, 2019 207.1, 2021 241.9, 2022 202.6, 2023 197.3 (down 40% from 2000, 57% from 1985). AFR 2023 442.1, EUR 11.2, ratio about 40. Nigeria 2023 992.8 (718.3 to 1,539.8); UK 8.3; ratio about 120. USA 2000 12.1, 2021 31.2, 2023 16.6. 7,605 country rows, 195 countries, 273 region rows.

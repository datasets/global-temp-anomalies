2024 is the hottest full year in this file, which covers 1880 to 2025: it was 1.28°C above the 1951–1980 average (1.57°C in NASA's estimate from land weather stations only), and 2025 was second at 1.19°C. 2026 is on course to be hotter: NASA's [January to November figures](https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv) average about 1.31°C. NASA GISTEMP temperature anomalies for the globe, both hemispheres and three latitude bands, from 1880 to 2025. Values are degrees Celsius relative to the 1951–1980 average.

## What stands out

2024 was the warmest complete year in this snapshot: about 1.3°C above the 1951–1980 average. The 2025 global land-ocean anomaly was about 1.2°C. These are not differences from the preindustrial baseline used in the Paris Agreement.

## Data

`data/global-temp-annual.csv` contains annual anomalies. `data/global-temp-5yr.csv` contains centered five-year arithmetic means, rounded to two decimal places. The first and last two years are blank in the smoothed file because a complete centered window is unavailable.

Both files retain the original eight columns: `Year`, `Land`, `Land and Ocean`, `N Hem`, `S Hem`, `Band 1`, `Band 2`, `Band 3`. The `Land` series is NASA's station-only global estimate, not simply the average over the world's land area. The other six series combine land and ocean temperatures. The latitude bands are northern extratropics, tropics and southern extratropics; NASA's source labels them 24N–90N, 24S–24N and 90S–24S.

## Revision and coverage

The December 2026 refresh replaces the former CDIAC-hosted GISTEMP version with NASA GISTEMP v4 throughout the history. Historical values have therefore changed; do not splice this release with older releases. All previous year keys and column names/types are retained, and ten years are added to each file. The legacy metadata labelled band boundaries 23.6°; this release follows NASA v4’s published 24° labels and does not claim exact geographic equivalence. NASA v4 also supplies latitude-band values before 1900, where the old files had gaps. The five-year means are calculated from the published annual values rather than copied from CDIAC's older tables. Incomplete 2026 annual observations are excluded.

## Source and licence

Primary sources: [NASA station-only global means](https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts.csv) and [NASA land-ocean zonal annual means](https://data.giss.nasa.gov/gistemp/tabledata_v4/ZonAnn.Ts+dSST.csv), downloaded 10 December 2026. [GISTEMP methodology and citation](https://data.giss.nasa.gov/gistemp/).

NASA-produced data are US government public-domain material. Credit NASA GISS, GISTEMP Team, GISTEMP v4 (2026), and Lenssen et al. (2019), Improvements in the GISTEMP uncertainty model, Journal of Geophysical Research: Atmospheres, doi:10.1029/2018JD029522. No NASA endorsement is implied. [NASA use guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/).

## Upkeep

This is a frozen snapshot captured 10 December 2026, with complete annual data through 2025. There is no scheduled refresh. A maintainer can run `python3 scripts/process.py` and the tests, then run DataPressr's data gate against HEAD before committing. The manual refresh workflow runs that same gate before its commit step. Any later refresh must also update this page's coverage, snapshot date and headline figures.

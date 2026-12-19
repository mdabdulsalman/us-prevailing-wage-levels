# US prevailing wage levels

**Live site:** [mdabdulsalman.github.io/us-prevailing-wage-levels](https://mdabdulsalman.github.io/us-prevailing-wage-levels/)

An interactive map and exact lookup of the US Department of Labor's prevailing wage levels (Level 1 to Level 4) for every occupation in OFLC's wage file (846 occupations, 530 wage areas), for the July 2026 to June 2027 wage year, with a **Predicted Feb 2027** view of the levels under DOL's new wage rule.

## What it shows

- A US map colored by the annual wage for the occupation and wage level you pick. Ten occupations are featured, and a search covers all 846 in OFLC's file; picking one redraws the whole page for it.
- An exact lookup: pick a state or territory (including DC, Puerto Rico, Guam and the US Virgin Islands), then a wage area or a county or town, to see OFLC's hourly and yearly rate at every level, the OEWS mean, and the predicted rate from February 9, 2027 with its percentile and the change. A whole-state view shows the median wage area with the lowest and highest.
- A link to any lookup, so it can be shared or bookmarked (for example `?occ=15-1252&st=WA&area=42660#lookup`).
- A light and dark mode switch.
- Tap a state to see its full Level 1 to Level 4 range.
- A metro area chart comparing wage ranges across metros.
- A side-by-side comparison of states and individual counties.
- A **Current / Predicted Feb 2027** switch. The predicted view recolors the map and shows every figure under the new rule, with the change from today beside each one.

Annual pay is the hourly rate times 2,080 hours, shown in thousands of dollars. Counties take the wage of the DOL wage area (metro or nonmetro region) they belong to.

## Predicted Feb 2027 view

DOL published a final rule on December 11, 2026 (Federal Register document 2026-25225) that raises the OEWS percentile behind each wage level for prevailing wage requests and LCAs filed on or after **February 9, 2027**:

| Level | Today | From Feb 9, 2027 |
|---|---|---|
| Level 1 · Entry | about 17th percentile | 34th |
| Level 2 · Qualified | about 34th | 52nd |
| Level 3 · Experienced | about 50th | 70th |
| Level 4 · Fully competent | about 67th | 88th |

How the prediction is worked out:

- Today Level 1 is the average of the bottom third of an area's OEWS wages and Level 4 the average of the top two-thirds, with Levels 2 and 3 as even steps between them.
- For each wage area and occupation, the page fits a log-normal wage curve that reproduces today's Level 1 and Level 4, then reads all four new levels off it at the 34th, 52nd, 70th and 88th percentiles.
- The statute's even-step formula for the middle levels (INA 212(p)(4)) would give Levels 2 and 3 about 8 to 9% higher. Levels 1 and 4 are the same either way.
- States, counties and metros are rebuilt from those wage areas.
- Applied to DOL's own illustrative averages, the method lands within about 4% of DOL's new figures at Levels 1 and 4, and about 7 to 8% below them at Levels 2 and 3.

Across the occupations here, the predicted levels are about 17% higher on average: Level 1 about +23%, Level 2 about +15%, Level 3 about +12% and Level 4 about +19%.

These are estimates. OFLC has not published official tables under the new rule, new OEWS data from July 2027 will move every figure, and the rule could still be challenged in court. The page's "What changes in February 2027" section lists the sources with their dates.

## Data source

Wage data comes from the DOL Office of Foreign Labor Certification (OFLC) Foreign Labor Application Gateway (FLAG):

- [OFLC Wage Data Downloads](https://flag.dol.gov/wage-data/wage-data-downloads), 2026–2027 wage files (ALC_Export and Geography)
- [OFLC Wage Search](https://flag.dol.gov/wage-data/wage-search) to look up an exact county

The February 2027 rule: [Federal Register, final rule 2026-25225](https://www.federalregister.gov/documents/2026/12/11/2026-25225/improving-wage-protections-for-the-temporary-and-permanent-employment-of-certain-foreign-nationals) (December 11, 2026).

## Files

- `index.html`: the page, its styles and its scripts, including the 2027 prediction
- `counties.js`: county to wage area data used by the county comparison and the 2027 prediction
- `data/`: the full OFLC wage file split for the browser: `occupations.json`, `areas.json` (wage areas and the counties in each state), and one `wages/<SOC>.json` per occupation with the hourly Level 1 to 4 and mean for every wage area
- `tools/build_data.py`: builds `data/` from the OFLC wage zip
- `.github/workflows/build-data.yml`: downloads the OFLC 2026-2027 wage zip and rebuilds `data/` when the build script changes, or when run by hand

## Run it locally

It is a static page with no build step.

1. Clone the repo.
2. Open `index.html` in a browser, or serve the folder, for example with `python3 -m http.server` and then visit http://localhost:8000.

An internet connection is needed for the web fonts and the US map shapes, which load from public CDNs.

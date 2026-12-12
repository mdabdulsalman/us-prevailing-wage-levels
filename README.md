# US prevailing wage levels

**Live site:** [mdabdulsalman.github.io/us-prevailing-wage-levels](https://mdabdulsalman.github.io/us-prevailing-wage-levels/)

An interactive map of the US Department of Labor's prevailing wage levels (Level 1 to Level 4) for a set of professional and engineering occupations, for the July 2026 to June 2027 wage year.

## What it shows

- A US map colored by the annual wage for the occupation and wage level you pick.
- Tap a state to see its full Level 1 to Level 4 range.
- A metro area chart comparing wage ranges across metros.
- A side-by-side comparison of states and individual counties.

Annual pay is the hourly rate times 2,080 hours, shown in thousands of dollars. Counties take the wage of the DOL wage area (metro or nonmetro region) they belong to.

## Data source

Wage data comes from the DOL Office of Foreign Labor Certification (OFLC) Foreign Labor Application Gateway (FLAG):

- [OFLC Wage Data Downloads](https://flag.dol.gov/wage-data/wage-data-downloads), 2026–2027 wage files (ALC_Export and Geography)
- [OFLC Wage Search](https://flag.dol.gov/wage-data/wage-search) to look up an exact county

## Files

- `index.html`: the page, its styles and its scripts
- `counties.js`: county to wage area data used by the county comparison

## Run it locally

It is a static page with no build step.

1. Clone the repo.
2. Open `index.html` in a browser, or serve the folder, for example with `python3 -m http.server` and then visit http://localhost:8000.

An internet connection is needed for the web fonts and the US map shapes, which load from public CDNs.

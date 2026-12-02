# SewerLineCostCalculator.com

Static site. Every number lives in `data.py`; `python3 build.py` rebuilds `dist/site/`, which Render publishes.

- `data.py`: sources, rates, city profiles, project records, site settings
- `calc.js`: the estimate formula (shared by the pages and the tests)
- `build.py`: page generator (titles, descriptions, canonical URLs, structured data, sitemap, robots.txt)
- `test.js`: `node test.js` runs the six calculator test cases
- `render.yaml`: Render static site and custom domain

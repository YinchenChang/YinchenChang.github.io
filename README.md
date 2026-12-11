# yinchenchang.github.io

Source for Andy Chang's public research site: essays and the AI Investment Maps (compute, software AI, physical AI). Built with GitHub Pages (Jekyll, minima theme).

- `index.md`, `about.md`, `writing.md` — pages
- `_posts/` — essays (`YYYY-MM-DD-title.md`)
- `map/index.md`, `zh/map/index.md` — the map page, three tabs: compute (layers in `_data/map.yml`), software AI and physical AI (`_data/map_software.json`, `_data/map_physical.json`)
- `physical/<ticker>/`, `software/<ticker>/`, `models/physical/`, `models/software/` — company pages and mirrored model pages for the physical AI and software AI maps, written by `tools/build_maps.py` from `company-models/physical_ai/map/dist/data.json` and `software_ai/map/dist/data.json`

- `nomics/<name>/` — mirrored -nomics pages (Tokenomics, Wattonomics, Siliconomics, Adoptonomics, Robonomics) from company-models gh-pages, written by `tools/build_nomics.py` (Taiwan valuation rows dropped, links kept on this site)

Weekly update, in this order: `python3 tools/build_coverage.py <company-models>`, then `python3 tools/build_maps.py <company-models>`, then (when a -nomics page changes) `python3 tools/build_nomics.py <gh-pages export> --cm <company-models>`, then `python3 tools/check_tw.py <company-models>`. Any of the three stops on a Taiwan valuation leak.
- `coverage/`, `zh/coverage/`, `stocks/<ticker>/` — company coverage, generated weekly by `tools/build_coverage.py` from the AI Investment Map (`company-models/markets/invest_map/dist/data.json`)
- `models/<folder>.html` — mirrored model pages (non-Taiwan, non-private only; written by `tools/build_coverage.py`)

No personal context. Company data and ratings come from the AI Investment Map. **Taiwan-listed stocks never show a target price** (nor upside, pessimistic-case price, rating, or the model page), on all three maps (Andy 2026-10-31; extended to the software AI and physical AI maps 2026-12-11). Taiwan is decided from every field a source has (currency, the map's tw flag, market); an unknown market stops the build. `tools/build_coverage.py` and `tools/build_maps.py` stop if a valuation field is set for a Taiwan stock; `tools/check_tw.py` also looks for each Taiwan stock's target number (for the physical AI map, rebuilt from upside x price) in every page. Items dated within 7 days show a blinking NEW badge (`data-new` attribute).

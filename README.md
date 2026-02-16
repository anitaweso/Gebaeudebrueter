# Gebäudebrüter — Berlin breeding sites

Compact toolkit for ingesting, cleaning, geocoding and publishing interactive maps of building‑breeding bird observations for Berlin.

## Table of contents
- Project summary
- Quick start
- Requirements & setup
- Common workflows
- Database & data files
- Scripts overview
- Publishing (GitHub Pages)
- Development & checks
- Contributing

## Data cleansing

- Overview: automated and manual steps are used to normalize, validate and flag imported records before maps are generated.
- Main scripts:
	- `data_cleansing.py` — runs normalization steps (trim/normalize text fields, standardize species names, remove inline originals).
	- `apply_cleaned_streets.py` — apply cleaned or corrected street names to address fields.
	- `apply_geocode_results.py` — merges external geocoding results back into the DB.
	- `apply_manual_review.py` — applies fixes from manual review CSVs (e.g. `reports/manual_review_missing_coords.csv`).
- Typical pipeline:
	1. Scrape raw entries into `brueter.sqlite`.
	2. Run `data_cleansing.py` to normalize fields and flag suspicious records.
	3. Clean street names and other address parts; re-run geocoding (`generateLocationForPageMap.py`) for missing/changed addresses.
	4. Perform manual review for unresolved coords and apply fixes via `apply_manual_review.py`.
	5. Export final cleaned datasets to `reports/` for publishing and map generation.
- Flags and QA: many scripts add flags or prefixed IDs; use `reports/` exports to inspect records that need review (see `reports/pipeline_summary.txt`).

- License & contact

## Project summary

This repository collects observations of building‑breeding birds, provides scripts to scrape and clean the data, geocode addresses, and generate interactive HTML map views (single‑species and multi‑species marker visualisations). The published maps live under `docs/` for GitHub Pages.

## Quick start

1. Clone the repository.
2. Create and activate a virtual environment (recommended).

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. (Optional) Add `api.key` in the project root if you want to enable Google Maps geocoding.

4. Populate the database and generate a map (examples below).

## Requirements & setup

- Python 3.10+ recommended (check `requirements.txt`).
- Install dependencies: `pip install -r requirements.txt`.
- On Windows, prefer PowerShell for the included scripts; POSIX shells work on WSL/macOS/Linux.

## Common workflows / usage examples

- Fetch new data (scrape):

```bash
python scripts/nabuPageScraper.py
```

- Run data cleansing / normalization:

```bash
python data_cleansing.py
```

- Geocode addresses (writes coordinates into `brueter.sqlite` or exports):

```bash
python scripts/generateLocationForPageMap.py
```

- Generate classic species map:

```bash
python scripts/long_lat_to_map_by_species.py
```

- Generate multi‑species marker map (v2):

```bash
python scripts/generateMultiSpeciesMap.py
```

Outputs (examples): `GebaeudebrueterMultiMarkers.html`, `GebaeudebrueterBerlinBySpecies.html` or files under `docs/` when publishing.

## Database & data files

- The primary working database is `brueter.sqlite` (or backups with `.bak`).
- Use `initializeDB.sql` to inspect schema and `inspect_db.py` to query or export data.
- Reports and exports are in the `reports/` folder (e.g. `reports/geolocated_all.csv`, `reports/all_data_with_flags.csv`).

## Scripts overview

Key scripts under `scripts/` (short):
- `nabuPageScraper.py` — scrape new entries.
- `generateLocationForPageMap.py` — geocode addresses (OSM Nominatim / optional Google).
- `generateMultiSpeciesMap.py` — build the v2 multi‑species marker HTML.
- `long_lat_to_map_by_species.py` — classic grouped species map.
- `ci_publish_maps.py` — helper to publish maps to `docs/` and push changes (CI-oriented).
- `check_*` scripts — health checks and QA (lat/lon, db state, marker presence).

For a fuller list, see the `scripts/` folder.

## Publishing (GitHub Pages)

To publish a generated HTML page to GitHub Pages, copy it into `docs/` and push the branch configured for Pages.

PowerShell example:

```powershell
Copy-Item -Path "GebaeudebrueterMultiMarkers.html" -Destination "docs/GebaeudebrueterMultiMarkers.html" -Force
git add docs/GebaeudebrueterMultiMarkers.html
git commit -m "Publish multi‑species map"
git push
```

If your Pages source is the `docs/` folder of the default branch, the copied file becomes public.

## Development & checks

- Run `scripts/check_db_state.py` and `scripts/check_latlon.py` to verify DB and coordinates.
- Use `reports/` CSVs to perform manual QA and spot edge cases.
- Add new data processing steps as standalone scripts in `scripts/` and document them in this README.

## Contributing

1. Open an issue describing the change or bug.
2. Create a branch, implement changes and tests where appropriate.
3. Submit a pull request with a clear description.

Be conservative about committing large generated binaries — publish generated HTML to `docs/` only.

## License & attribution

This project includes a `LICENSE` file. Verify any external data sources for licensing (e.g., scraped pages, mapping APIs) before redistribution.

## Contact / Maintainer

Maintainership notes, issue reporting and contact info can be added here (or point to the repository owner for issues and PRs).

---
Tell me which of these you'd like next.

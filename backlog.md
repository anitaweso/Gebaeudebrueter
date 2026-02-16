# Backlog: Repository Restructure & Script Modularization

## 1) Current app scope (as-is)

- End-to-end workflow:
  - Scrape building-breeding records from NABU pages.
  - Clean and normalize records.
  - Prepare and run geocoding.
  - Merge geocode results into DB.
  - Generate interactive HTML maps.
  - Publish map artifacts to `docs/`.
- Primary outputs:
  - `GebaeudebrueterMultiMarkers.html` as active map HTML output.
  - QA/report exports in `reports/`.
- Existing orchestration entrypoint:
  - `scripts/run_full_pipeline.py`.

---

## 2) Structural findings (current pain points)

- `scripts/` currently mixes:
  - production pipeline scripts,
  - deploy/CI helpers,
  - export/report scripts,
  - one-off debug/inspection scripts.
- Several scripts are monolithic and combine multiple concerns.
  - Example: `scripts/generateMultiSpeciesMap.py` combines DB query, transform, UI logic, and inline CSS/JS in one file.
- Root folder contains many runtime artifacts and backups, reducing clarity.
- UI assets are mostly embedded in generated HTML rather than reusable external files.

---

## 3) Target directory architecture

Proposed incremental structure:

```text
src/
  gb/
    common/
      config.py
      db.py
      io.py
      logging.py
    ingest/
      fetch.py
      parse.py
      normalize.py
      upsert.py
    cleaning/
      normalize_fields.py
      dedup.py
      plz_validation.py
      missing_fields.py
      manual_review.py
    geocode/
      providers/
        osm.py
        google.py
      batch.py
      apply_results.py
    maps/
      query.py
      transform.py
      render.py
      templates/
    reporting/
      exports.py
      qa_reports.py
      summaries.py
    deploy/
      publish_docs.py
      ci_publish.py
scripts/
  pipeline/
  deploy/
  reporting/
tools/
  debug/
docs/
  assets/
    css/
    js/
```

Notes:
- Keep `scripts/` as thin wrappers (10–40 lines) that call reusable module code in `src/gb/...`.
- Move one-off diagnostics to `tools/debug/`.

---

## 4) Backlog themes and tasks

### A. Foundation and boundaries

- [x] Create `src/gb/common` package with shared utilities:
  - `config.py` for constants/paths
  - `db.py` for DB connection/query helpers
  - `io.py` for CSV/report writing helpers
  - `logging.py` for consistent logs
- [x] Add minimal package init files (`__init__.py`) and import-safe structure.
- [x] Keep backward compatibility via existing scripts.

### B. Split monolithic scripts

- [x] Refactor `scripts/generateMultiSpeciesMap.py` into:
  - `src/gb/maps/query.py`
  - `src/gb/maps/transform.py`
  - `src/gb/maps/render.py`
  - `src/gb/maps/templates/` (HTML template pieces)
- [ ] Refactor `scripts/nabuPageScraper.py` into:
  - `src/gb/ingest/fetch.py`
  - `src/gb/ingest/parse.py`
  - `src/gb/ingest/normalize.py`
  - `src/gb/ingest/upsert.py`
- [ ] Replace long date-normalization `if` chains with dictionary mappings + helper functions.

### C. Script redistribution by purpose

- [ ] Move operational pipeline wrappers to `scripts/pipeline/`.
- [ ] Move publish/CI wrappers to `scripts/deploy/`.
- [ ] Move report/export wrappers to `scripts/reporting/`.
- [ ] Move ad-hoc investigation scripts (`debug_*`, `show_*`, ad-hoc compares) to `tools/debug/`.
- [ ] Keep naming convention: `verb_subject.py` (e.g., `export_geolocated.py`).

### D. UI asset externalization

- [x] Move inline map CSS into `docs/assets/css/map-controls.css`.
- [x] Move inline map JS into `docs/assets/js/map-controls.js`.
- [x] Update map renderer to reference external assets.
- [x] Keep generated HTML lightweight and template-driven.

### E. Data and runtime artifact hygiene

- [ ] Consolidate runtime logs/artifacts under `out/` or `reports/` consistently.
- [ ] Keep DB backups out of root where possible (e.g., `data/backups/`), update `.gitignore` accordingly.
- [ ] Document which generated files are source-of-truth vs disposable.

### F. Testing and quality gates

- [ ] Add `tests/` for critical pure logic:
  - dedup heuristics
  - PLZ validation/outlier rules
  - species/status normalization
  - map transform model generation
- [ ] Add basic CI checks for import errors and key wrapper script execution.

---

## 5) Suggested distribution rules (going forward)

- Pipeline logic belongs in `src/gb/...`, not in `scripts/`.
- Wrappers in `scripts/` should only parse args and call module functions.
- Debug scripts must not live next to production pipeline wrappers.
- Reusable presentation assets (CSS/JS) should be external files under `docs/assets/`.
- Reports should be generated to `reports/` with stable naming and clear provenance.

---

## 6) Incremental migration plan

### Phase 1 (safe, low risk)

- [x] Create `src/gb/common` and wire 2–3 scripts to shared DB/config/logging helpers.
- [x] Keep current script names/entrypoints intact.

### Phase 2 (high value)

- [x] Split `generateMultiSpeciesMap.py` into query/transform/render modules.
- [ ] Split `nabuPageScraper.py` into fetch/parse/upsert modules.

### Phase 3 (cleanup)

- [ ] Redistribute script wrappers into `scripts/pipeline`, `scripts/deploy`, `scripts/reporting`.
- [ ] Move one-off utilities to `tools/debug`.

### Phase 4 (frontend maintainability)

- [x] Externalize CSS/JS for map controls into `docs/assets`.
- [x] Template map HTML generation.

### Phase 5 (stability)

- [ ] Add tests for core transforms and validation rules.
- [ ] Add lightweight CI checks and minimal developer docs for running pipeline stages.

---

## 7) Immediate next action proposal

1. Implement Phase 1 scaffolding (`src/gb/common`) and refactor:
   - `scripts/run_full_pipeline.py` (shared config/logging)
   - one geocode/apply wrapper
   - one reporting wrapper
2. Keep behavior unchanged.
3. Validate with a dry-run pipeline command and summarize diffs.

---

## 8) Phase 1 progress (2026-02-16)

Completed in this step:

- Added package scaffold:
  - `src/gb/__init__.py`
  - `src/gb/common/__init__.py`
  - `src/gb/common/config.py`
  - `src/gb/common/db.py`
  - `src/gb/common/io.py`
  - `src/gb/common/log.py`
- Refactored wrappers to use shared helpers (behavior preserved):
  - `scripts/run_full_pipeline.py`
  - `scripts/export_geolocated.py`
  - `scripts/check_db_state.py`
  - `scripts/apply_geocode_results.py`
  - `scripts/check_geocode_counts.py`
  - `scripts/export_full_dataset.py`
  - `scripts/export_no_geocoords.py`
  - `scripts/db_counts.py`
  - `scripts/count_geoloc.py`
  - `scripts/report_coords_summary.py`
  - `scripts/export_all_with_flags.py`
  - `scripts/check_geo_plz.py`
  - `scripts/export_full_db_to_csv.py`
  - `scripts/map_counts.py`
  - `scripts/count_sql_map_rows.py`
  - `scripts/count_markers.py`
  - `scripts/check_marker_presence.py`
  - `README.md` note for shared wrapper pattern

Remaining Phase 1 work:

- Refactor additional wrappers to shared helpers (ongoing).
- Standardize wrapper bootstrap/import pattern.
- Add minimal developer note on `src/gb/common` usage in README/backlog.

---

## 9) Phase 2 progress (2026-02-16)

Completed in this step (safe first extraction slice):

- Added `src/gb/maps` package scaffold:
  - `src/gb/maps/__init__.py`
  - `src/gb/maps/multispecies.py`
- Moved multi-species map shared constants/helpers from script into module:
  - `SPECIES_COLORS`
  - `STATUS_INFO`
  - `STATUS_PRIORITY`
  - `NEUTRAL_FILL`
  - `pick_primary_status(...)`
  - `species_list_from_row(...)`
  - `conic_gradient_for_species(...)`
  - `build_divicon_html(...)`
- Rewired `scripts/generateMultiSpeciesMap.py` to import and use these from `gb.maps.multispecies`.
- Verified diagnostics on modified files: no errors reported.

Next Phase 2 slices (planned):

- Extract DB query assembly + schema fallback into `src/gb/maps/query.py`.
- Extract row-to-marker transformation into `src/gb/maps/transform.py`.
- Keep render/injection flow in script until query/transform are stable, then extract renderer pieces.

Update (same day, next slice completed):

- Added `src/gb/maps/query.py` with `fetch_multispecies_rows(cursor)`.
- Moved the multi-species SQL + schema fallback (`sqlite3.OperationalError`) out of `scripts/generateMultiSpeciesMap.py` into the query module.
- Rewired `scripts/generateMultiSpeciesMap.py` to call `fetch_multispecies_rows(cur)`.
- Verified diagnostics on modified files: no errors reported.

Adjusted upcoming slices:

- Next: extract row-to-marker transformation helpers into `src/gb/maps/transform.py`.
- Then: extract remaining render/injection pieces after transform boundaries are stable.

Update (same day, next slice completed):

- Added `src/gb/maps/transform.py` with `build_marker_payload(...)` and focused helper functions for:
  - Berlin PLZ validity check
  - coordinate selection/parsing (Google preferred, OSM fallback)
  - address selection (`strasse_original` fallback logic)
  - popup/mailto HTML assembly
- Rewired marker loop in `scripts/generateMultiSpeciesMap.py` to use `build_marker_payload(...)` and keep only marker rendering orchestration.
- Verified diagnostics on modified files: no errors reported.

Adjusted upcoming slice:

- Next: extract remaining map render/injection pieces (modal/style/script injection blocks) into a dedicated render helper module while preserving output.

Update (same day, next slice completed):

- Added `src/gb/maps/render.py` with:
  - `format_stand_display(last_raw)`
  - `inject_map_ui(map_obj, controls_html, stand_display, marker_count)`
- Moved stand-date formatting and UI injection blocks (controls placeholder replacement, modal/style/script injection, marker counter overlay) out of `scripts/generateMultiSpeciesMap.py`.
- Rewired `scripts/generateMultiSpeciesMap.py` to call render helpers instead of embedding injection block inline.
- Verified diagnostics on modified files: no errors reported.

Adjusted upcoming Phase 2 target:

- Next: stabilize module interfaces and begin splitting remaining monolith concerns (e.g. controls template asset handling) with behavior-preserving checks.

Update (same day, next slice completed):

- Added external controls template asset:
  - `src/gb/maps/templates/multispecies_controls.html`
- Added template builder module:
  - `src/gb/maps/controls_template.py` with `build_controls_html(...)`
- Rewired active controls HTML generation in `scripts/generateMultiSpeciesMap.py` to use `build_controls_html(...)`.
- Verified diagnostics on modified files: no errors reported.

Remaining cleanup in this area:

- Remove now-legacy inline `controls_html` literal from `scripts/generateMultiSpeciesMap.py` after one additional behavior check pass.

Final cleanup completed:

- Replaced `scripts/generateMultiSpeciesMap.py` with a fully modularized version that no longer contains the legacy inline controls template literal.
- Active controls HTML generation now exclusively uses `src/gb/maps/templates/multispecies_controls.html` via `src/gb/maps/controls_template.py`.

---

## 10) Data quality exclusion workflow (2026-02-16)

Completed in this step:

- Added persistent exclusion flag support in DB:
  - `gebaeudebrueter.dataExcluded` is used to exclude low-quality map rows from rendering.
- Implemented map-query-side exclusion handling:
  - `src/gb/maps/query.py` now applies `(dataExcluded IS NULL OR dataExcluded=0)` when the column exists.
- Added maintenance script for ongoing updates:
  - `scripts/update_data_excluded.py`
  - modes: `add` (default), `sync`, `clear`
  - candidate export: `reports/data_excluded_candidates.csv`
- Applied current validation result persistently:
  - 92 rows flagged `dataExcluded=1`
  - resulting map marker count: 2413
- Documented operational usage:
  - README section “Persistent map exclusions (`dataExcluded`)”.

Next follow-up (optional):

- Add a lightweight CI check that runs `scripts/update_data_excluded.py --mode add` in dry validation mode and reports candidate deltas.

---

## 11) Legacy map cleanup progress (2026-02-16)

Completed in this step:

- Removed legacy map generators and wrappers (single-species / Meldungen):
  - `scripts/long_lat_to_map_by_species.py`
  - `scripts/generateLocationMap.py`
  - `long_lat_to_map_by_species.py`
  - `generateLocationMap.py`
  - `scripts/generateLocationMap.py.feature`
- Updated pipeline/deploy helper scripts to use active multi-species map generation only:
  - `scripts/ci_publish_maps.py`
  - `scripts/run_full_pipeline.py`
- Removed legacy map artifacts no longer used in publishing flow:
  - `docs/GebaeudebrueterBerlinBySpecies.html`
  - `GebaeudebrueterMeldungen.html`
- Updated diagnostic/report scripts that previously expected legacy map files:
  - `scripts/map_counts.py`
  - `scripts/find_omitted_map_ids.py`
  - `scripts/debug_ids_extract.py`

Remaining follow-up (optional):

- Clean or rotate historical report text files that still mention removed legacy scripts (e.g. older `reports/pipeline_summary.txt` entries).

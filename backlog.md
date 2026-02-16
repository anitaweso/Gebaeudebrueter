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
  - `GebaeudebrueterMultiMarkers.html` and other map HTML pages.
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

- [ ] Create `src/gb/common` package with shared utilities:
  - `config.py` for constants/paths
  - `db.py` for DB connection/query helpers
  - `io.py` for CSV/report writing helpers
  - `logging.py` for consistent logs
- [ ] Add minimal package init files (`__init__.py`) and import-safe structure.
- [ ] Keep backward compatibility via existing scripts.

### B. Split monolithic scripts

- [ ] Refactor `scripts/generateMultiSpeciesMap.py` into:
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

- [ ] Move inline map CSS into `docs/assets/css/map-controls.css`.
- [ ] Move inline map JS into `docs/assets/js/map-controls.js`.
- [ ] Update map renderer to reference external assets.
- [ ] Keep generated HTML lightweight and template-driven.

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

- [ ] Create `src/gb/common` and wire 2–3 scripts to shared DB/config/logging helpers.
- [ ] Keep current script names/entrypoints intact.

### Phase 2 (high value)

- [ ] Split `generateMultiSpeciesMap.py` into query/transform/render modules.
- [ ] Split `nabuPageScraper.py` into fetch/parse/upsert modules.

### Phase 3 (cleanup)

- [ ] Redistribute script wrappers into `scripts/pipeline`, `scripts/deploy`, `scripts/reporting`.
- [ ] Move one-off utilities to `tools/debug`.

### Phase 4 (frontend maintainability)

- [ ] Externalize CSS/JS for map controls into `docs/assets`.
- [ ] Template map HTML generation.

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

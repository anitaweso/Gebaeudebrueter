# Transfer-Checkliste (Dev -> Produktiv)

Ziel: MultiMarkers-Stand inkl. UI-Fixes, E-Mail-Routing und Pipeline-Anpassungen sicher in die produktive Instanz übernehmen.

## 1) Pflicht-Transfer (funktional)

Diese Dateien müssen übernommen werden:

- [docs/assets/js/map-controls.js](docs/assets/js/map-controls.js)
- [docs/assets/css/map-controls.css](docs/assets/css/map-controls.css)
- [src/gb/maps/templates/multispecies_controls.html](src/gb/maps/templates/multispecies_controls.html)
- [scripts/generateMultiSpeciesMap.py](scripts/generateMultiSpeciesMap.py)
- [src/gb/maps/transform.py](src/gb/maps/transform.py)
- [GebaeudebrueterMultiMarkers.html](GebaeudebrueterMultiMarkers.html)
- [docs/GebaeudebrueterMultiMarkers.html](docs/GebaeudebrueterMultiMarkers.html)

## 2) Pflicht-Transfer (Routing/Entry)

- [index.html](index.html)
- [docs/index.html](docs/index.html)

## 3) Pflicht-Transfer (Pipeline/CI)

- [scripts/run_full_pipeline.py](scripts/run_full_pipeline.py)
- [scripts/ci_publish_maps.py](scripts/ci_publish_maps.py)
- [scripts/find_omitted_map_ids.py](scripts/find_omitted_map_ids.py)
- [scripts/map_counts.py](scripts/map_counts.py)
- [scripts/debug_ids_extract.py](scripts/debug_ids_extract.py)

## 4) Optional (Dokumentation)

- [README.md](README.md)
- [README_SHORT.md](README_SHORT.md)
- [backlog.md](backlog.md)

## 5) In Produktiv entfernen (falls noch vorhanden)

Nur entfernen, wenn eure Produktivinstanz vollständig auf MultiMarkers umgestellt ist:

- [docs/GebaeudebrueterBerlinBySpecies.html](docs/GebaeudebrueterBerlinBySpecies.html)
- [GebaeudebrueterMeldungen.html](GebaeudebrueterMeldungen.html)
- [scripts/generateLocationMap.py](scripts/generateLocationMap.py)
- [scripts/generateLocationMap.py.feature](scripts/generateLocationMap.py.feature)
- [scripts/long_lat_to_map_by_species.py](scripts/long_lat_to_map_by_species.py)
- [generateLocationMap.py](generateLocationMap.py)
- [long_lat_to_map_by_species.py](long_lat_to_map_by_species.py)
- [readme.txt](readme.txt)

## 6) Verifikations-Check nach Transfer

1. Lokal starten:
   - python -m http.server 8000
2. Seiten prüfen:
   - /GebaeudebrueterMultiMarkers.html
   - /docs/GebaeudebrueterMultiMarkers.html
3. Funktion prüfen:
   - Filter-Panel öffnet/schließt (Desktop + Mobile)
   - Marker und Popups vorhanden
   - Meldelink zeigt To=meldung@gebaeudebrueter-in-berlin.de und CC=detlefdev@gmail.com
   - Feedback-Link zeigt detlefdev@gmail.com
4. Smoke-Checks ausführen:
   - python scripts/check_db_state.py
   - python scripts/check_latlon.py
   - python scripts/check_marker_presence.py

## 7) Go-Live-Reihenfolge

1. Pflicht-Transfer aus Abschnitt 1-3 übernehmen.
2. Optional Abschnitt 4 nachziehen.
3. Optional Bereinigung aus Abschnitt 5 durchführen.
4. Verifikation aus Abschnitt 6 durchführen.
5. Erst danach veröffentlichen/pushen.

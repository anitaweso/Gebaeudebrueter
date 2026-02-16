import sqlite3
import csv
import os

DB = os.environ.get('BRUETER_DB', 'brueter.sqlite')
OUT_CSV = 'reports/geolocated_all.csv'

conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

# Columns to extract from gebaeudebrueter
gb_cols = ['web_id','bezirk','plz','ort','strasse','anhang','beschreibung',
           'mauersegler','kontrolle','sperling','ersatz','schwalbe','wichtig',
           'star','sanierung','fledermaus','verloren','andere']

# header for output
out_fields = ['web_id','provider','latitude','longitude','location','complete_response'] + gb_cols[1:]

rows = []

# query OSM
cur.execute('SELECT g.web_id, g.latitude, g.longitude, g.location, g.complete_response, b.* '
            'FROM geolocation_osm g JOIN gebaeudebrueter b ON b.web_id = g.web_id')
for r in cur.fetchall():
    row = {
        'web_id': r['web_id'],
        'provider': 'osm',
        'latitude': r['latitude'],
        'longitude': r['longitude'],
        'location': r['location'],
        'complete_response': r['complete_response']
    }
    for col in gb_cols[1:]:
        row[col] = r[col]
    rows.append(row)

# query Google
cur.execute('SELECT g.web_id, g.latitude, g.longitude, g.location, g.complete_response, b.* '
            'FROM geolocation_google g JOIN gebaeudebrueter b ON b.web_id = g.web_id')
for r in cur.fetchall():
    row = {
        'web_id': r['web_id'],
        'provider': 'google',
        'latitude': r['latitude'],
        'longitude': r['longitude'],
        'location': r['location'],
        'complete_response': r['complete_response']
    }
    for col in gb_cols[1:]:
        row[col] = r[col]
    rows.append(row)

# write CSV
os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
with open(OUT_CSV, 'w', newline='', encoding='utf-8') as fh:
    writer = csv.DictWriter(fh, fieldnames=out_fields)
    writer.writeheader()
    for r in rows:
        out = {k: r.get(k, '') for k in out_fields}
        writer.writerow(out)

print(f'Wrote {len(rows)} rows to {OUT_CSV}')

conn.close()

import sqlite3
conn=sqlite3.connect('brueter.sqlite')
cur=conn.cursor()
for t in ('geolocation_osm','geolocation_google'):
    try:
        cur.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"{t}:", cur.fetchone()[0])
    except Exception as e:
        print(f"{t}: ERROR -", e)
try:
    cur.execute("SELECT COUNT(DISTINCT web_id) FROM (SELECT web_id FROM geolocation_osm UNION ALL SELECT web_id FROM geolocation_google)")
    print('distinct_web_ids_with_geoloc:', cur.fetchone()[0])
except Exception as e:
    print('distinct_web_ids_with_geoloc: ERROR -', e)
conn.close()

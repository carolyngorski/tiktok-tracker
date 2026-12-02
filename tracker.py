import csv
import sqlite3

conn = sqlite3.connect("tracker.db")

conn.execute("""

CREATE TABLE IF NOT EXISTS videos (

date TEXT,
product TEXT,
hook TEXT,
sound TEXT,
length_sec INTEGER,
format TEXT,
views INTEGER,
commission REAL
)
""")

conn.execute("DELETE FROM videos")

with open("videos_sample.csv") as f:

    reader = csv.DictReader(f)
    for row in reader:
        conn.execute("INSERT INTO videos VALUES (?,?,?,?,?,?,?,?)",(row["date"], row["product"], row["hook"], row["sound"], row["length_sec"], row["format"], row["views"], row["commission"]))
conn.commit()

results = conn.execute("SELECT hook,ROUND(SUM(commission)/SUM(views),4) FROM videos GROUP BY hook ORDER BY SUM(commission)/SUM(views) DESC").fetchall()
    

for result in results:
    print(result[0], result[1])
 

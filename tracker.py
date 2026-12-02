import csv
import sqlite3
import matplotlib.pyplot as plt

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


for column in ["hook", "product", "sound", "format"]:

    results = conn.execute(f"SELECT {column},ROUND(SUM(commission)/SUM(views),4) FROM videos GROUP BY {column} ORDER BY SUM(commission)/SUM(views) DESC").fetchall()
    
    hooks = []
    values = []
    for result in results:
        hooks.append(result[0])
        values.append(result[1])

    plt.figure(figsize=(12,6))
    plt.xlabel("Commission per view")
    plt.barh(hooks, values)
    plt.gca().invert_yaxis()
    plt.title(column)
    plt.tight_layout()
    plt.show()



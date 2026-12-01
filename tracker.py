import csv

with open("videos_sample.csv") as f:

    reader = csv.DictReader(f)
    for row in reader:
        print(row["product"])
 

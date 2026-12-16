import csv

with open("statement.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print (row)
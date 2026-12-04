import csv

with open("employe.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

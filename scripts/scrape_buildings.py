import requests
import csv
from bs4 import BeautifulSoup

response = requests.get("https://www.unr.edu/building-directory")
html = response.text

soup = BeautifulSoup(html, "html.parser")

with open("./data/buildings.csv", "w", newline="") as fp:
    writer = csv.writer(fp)
    writer.writerow(["building_code", "building_name"])
    for el in soup.find_all(class_="info"):
        name = el.find_next(class_="name")
        code = el.find_next(class_="facility-code").find_next("span")

        writer.writerow([code.text, name.text])

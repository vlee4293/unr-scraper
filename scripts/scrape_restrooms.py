from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import re
import csv


def parse_label(s):
    match = re.search(r": ([A-Z-]+) ([#A-Z0-9]+)", s)
    if match:
        return match.group(1), match.group(2)


# Setup Chrome driver
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Run without opening a browser window
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()), options=options
)

# Go to a page
driver.get(
    "https://maps.unr.edu/?id=2118#!bm/?ct/78366,78492,78502,79661,79672,81297,79660,78444,78501,78503,79662,79676,79667,79686,79688,80353,79681,79668,79687,79689,80354,79679,79197,80319,79680,79669,80352?m/891751?s"
)

try:
    # Find all elements with the class
    elements = WebDriverWait(driver, 5).until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "maplibregl-marker"))
    )

    with open("./data/restrooms.csv", "w", newline="") as fp:
        writer = csv.writer(fp)
        writer.writerow(["building_code", "room_code"])
        # Print their text
        for el in elements:
            label = el.get_attribute("aria-label")
            parsed = parse_label(label)
            if parsed:
                writer.writerow(parsed)


finally:
    driver.quit()

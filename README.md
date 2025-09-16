# A simple scraper for UNR bathrooms and buildings
## Buildings
Using the `requests` Python package, we extracted all the building codes and names from the publicly available building directory.

```bash
python ./scripts/scrape_buildings.py
```

## Bathrooms
Since the UNR's interactive campus map is the only resource for bathroom information, we use `Selenium` instead of `requests` since it is heavily uses JS to load elements.

```bash
python ./scripts/scrape_restrooms.py
```

## Cross Reference
To ensure that the building codes of each data source corresponded with each other, a simple cross reference was done in a Jupyter notebook. The resulting buildings with no bathrooms are exported to the output directory as a CSV.

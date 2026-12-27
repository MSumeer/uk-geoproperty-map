from pathlib import Path
import requests
import datetime

base_url = "https://price-paid-data.publicdata.landregistry.gov.uk"
folder = Path("data")
folder.mkdir(exist_ok=True)
current_year = datetime.datetime.now().year

for year in range(2016, current_year + 1):

    csv_url = f"{base_url}/pp-{year}.csv"
    file_path = folder / f"{year}.csv"

    if file_path.exists() and year != current_year:
        print(f"skipping year {year} - data already downloaded")
        continue

    print(f"downloading year: {year}")
    response = requests.get(csv_url, timeout=60)
    response.raise_for_status()

    print(f"saving year: {year}")
    with open(file_path, "wb") as f:
        f.write(response.content)








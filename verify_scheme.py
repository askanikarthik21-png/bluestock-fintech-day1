
import requests
import json
import time

url = "https://api.mfapi.in/mf"
limit = 1000
offset = 0

all_schemes = []

while True:
    try:
        response = requests.get(
            url,
            params={"limit": limit, "offset": offset},
            timeout=60
        )

        if response.status_code == 429:
            try:
                wait = int(response.headers.get("Retry-After", 60))
            except ValueError:
                wait = 60

            print(f"Rate limited. Waiting {wait} seconds...")
            time.sleep(wait)
            continue

        response.raise_for_status()
        batch = response.json()

        if not batch:
            break

        all_schemes.extend(batch)

        with open("schemes_backup.json", "w") as file:
            json.dump(all_schemes, file, indent=2)

        print("Downloaded:", len(all_schemes))

        if len(batch) < limit:
            break

        offset += limit
        time.sleep(3)

    except requests.RequestException as error:
        print("Error:", error)
        break

print("Total saved:", len(all_schemes))

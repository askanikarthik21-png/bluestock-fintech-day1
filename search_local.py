
import json

with open("schemes_backup.json", "r") as file:
    schemes = json.load(file)

print("ICICI Prudential matching schemes:\n")

for item in schemes:
    name = item.get("schemeName", "")

    if "icici prudential" in name.lower():
        if "bluechip" in name.lower() or "large cap" in name.lower():
            print(
                "Code:", item.get("schemeCode"),
                "| Name:", name
            )

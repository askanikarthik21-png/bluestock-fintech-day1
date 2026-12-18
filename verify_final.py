
import requests

schemes = {
    "HDFC Top 100 Direct Growth": 119018,
    "SBI Bluechip Regular Growth": 103504,
    "ICICI Bluechip Regular Growth": 108466,
    "Nippon Large Cap Regular Growth": 106235,
    "Axis Bluechip Regular Growth": 112277,
    "Kotak Bluechip Regular Growth": 114458
}

for expected_name, code in schemes.items():

    print("\n" + "=" * 60)
    print("Expected:", expected_name)
    print("Scheme Code:", code)

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()
        meta = data.get("meta", {})

        print("Actual Name:", meta.get("scheme_name"))
        print("Fund House:", meta.get("fund_house"))
        print("Category:", meta.get("scheme_category"))
        print("API Code:", meta.get("scheme_code"))

        nav_data = data.get("data", [])
        print("NAV Records:", len(nav_data))

    except requests.RequestException as error:
        print("API Error:", error)


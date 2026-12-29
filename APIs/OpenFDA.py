# import httpx
# import json
# import pprint

# url = "https://api.fda.gov/drug/event.json"
# params = {"limit":1}

# try:
#     response = httpx.get(url, params=params)
#     # print(response)
#     # print(response.status_code)
#     # print(response.url)
#     # print(response.json())
#     # print(json.dumps(response.json(), indent = 4))
#     # pprint.pprint(response.json())
#     response.raise_for_status()
#     data = response.json()
#     first_result = data["results"][0]
#     print("Sample Keys Returned:", list(first_result.keys()))
#     print("Safety Report ID:", first_result.get("safetyreportid"))
# except httpx.RequestError as err:
#     print(err)
# except httpx.HTTPStatusError as err:
#     print(err)

import argparse

import httpx


def fetch_fda_events(search: str | None, limit: int) -> None:
    url = "https://api.fda.gov/drug/event.json"
    params = {"search" : search, "limit": limit}

    try:
        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        print(f"Success ({response.status_code}) | URL: {response.url}")
        print(f"Fetched {len(data.get('results', []))} record(s).\n")

        for item in data.get("results", []):
            print(f"- Report ID: {item.get('safetyreportid')}")

    except httpx.HTTPError as exc:
        print(f"Request failed: {exc}")

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Test a live GET request against the OpenFDA Drug Event API."
    )
    parser.add_argument(
        "-s", "--search",
        help="Optional search query (e.g., 'patient.drug.medicinalproduct:aspirin')"
    )
    parser.add_argument(
        "-l", "--limit",
        type=int,
        default=1,
        help="Number of records to fetch (default: 1)"
    )

    args = parser.parse_args()
    fetch_fda_events(args.search, args.limit)

if __name__ == "__main__":
    main()
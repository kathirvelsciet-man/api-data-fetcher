import requests
import csv
import json
import logging
from datetime import datetime

# Logging setup
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

url = "https://jsonplaceholder.typicode.com/users"

try:
    start_time = datetime.now()

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    # Save raw response
    with open("raw_response.json", "w") as f:
        json.dump(data, f, indent=4)

    def normalize_user(user):
        return {
            "id": user.get("id"),
            "name": user.get("name", "").strip(),
            "email": user.get("email", "").lower(),
            "city": user.get("address", {}).get("city", "N/A")
        }

    rows = [normalize_user(user) for user in data]

    output_file = "users.csv"

    with open(output_file, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "name", "email", "city"])
        writer.writeheader()
        writer.writerows(rows)

    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()

    logging.info(f"Fetched {len(rows)} records")
    logging.info(f"Saved CSV at {output_file}")
    logging.info(f"Fetch duration: {duration} seconds")

    print("Project completed successfully!")

except Exception as e:
    logging.error(f"Error occurred: {str(e)}")
    print("Something went wrong. Check app.log")
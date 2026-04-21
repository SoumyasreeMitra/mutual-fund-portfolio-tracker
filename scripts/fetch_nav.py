import requests
import os
from datetime import datetime

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW = os.path.join(BASE_DIR, "raw_data")
LOG_FILE = os.path.join(BASE_DIR, "logs", "pipeline.log")

URL = "https://www.amfiindia.com/spages/NAVAll.txt"

def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

def fetch_data():
    try:
        response = requests.get(URL)

        if response.status_code == 200:
            filename = f"nav_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            filepath = os.path.join(RAW, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(response.text)

            log(f"Fetched NAV data and saved as {filename}")

        else:
            log(f"Failed to fetch data: Status {response.status_code}")

    except Exception as e:
        log(f"Error fetching data: {str(e)}")

if __name__ == "__main__":
    fetch_data()
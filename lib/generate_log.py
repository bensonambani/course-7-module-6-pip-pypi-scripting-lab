#!/usr/bin/env python3
from datetime import datetime


def generate_log(log_data):
    """Write log_data to log_YYYYMMDD.txt, one entry per line."""
    if not isinstance(log_data, list):
        raise ValueError("log_data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # An empty list still creates a valid (empty) file
    with open(filename, "w") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data():
    """Fetch a sample post using the requests package."""
    import requests

    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])

import csv
import time
import json
import time
from pathlib import Path

def extract_data():
    input_file = Path("data/penguins.csv")

    with open(input_file, "r", newline="") as file:
        reader = csv.DictReader(file)
        penguins = [row for row in reader]

    return penguins

def transform_data(penguins):
    groups = {}
    rejected = 0

    for penguin in penguins:
        body_mass = penguin["body_mass_g"]

        if body_mass == "NA" or body_mass == "":
            rejected += 1
            continue

        try:
            body_mass = float(body_mass)
        except ValueError:
            rejected += 1
            continue

        if body_mass <= 0:
            rejected += 1
            continue

        species = penguin["species"]
        island = penguin["island"]

        body_mass_kg = body_mass / 1000
        key = (species, island)

        if key not in groups:
            groups[key] = {"total": 0, "count": 0}

        groups[key]["total"] += body_mass_kg
        groups[key]["count"] += 1

    summary = []

    for key, values in groups.items():
        summary.append({
            "species": key[0],
            "island": key[1],
            "penguin_count": values["count"],
            "average_body_mass_kg": round(
                values["total"] / values["count"], 2
            )
        })

    return summary, rejected

def load_data(summary):
    output_file = Path("output/penguin_summary.csv")

    with open(output_file, "w", newline="") as file:
        fieldnames = [
            "species",
            "island",
            "penguin_count",
            "average_body_mass_kg"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary)

def run_pipeline():
    start_time = time.time()

    penguins = extract_data()
    summary, rejected = transform_data(penguins)
    load_data(summary)

    elapsed_time = time.time() - start_time

    print("Records read:", len(penguins))
    print("Records rejected:", rejected)
    print("Records written:", len(summary))
    print("Elapsed time:", round(elapsed_time, 4), "seconds")

if __name__ == "__main__":
    run_pipeline()
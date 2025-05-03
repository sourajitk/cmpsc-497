import os
import re
import csv
from pathlib import Path
from collections import defaultdict

# === Config === #
report_dir = Path("output/fishinv_reports")  # Change if needed
summary_csv = "summary_metrics.csv"
species_csv = "species_totals.csv"

# === Data Storage === #
summary_data = []
species_matrix = defaultdict(dict)
all_species = set()

# === Regex Helpers === #
int_match = re.compile(r"(\d+)")
float_match = re.compile(r"(\d+\.\d+)")

# === Parse Each Report === #
for report_path in report_dir.glob("*.txt"):
    with open(report_path, "r") as f:
        lines = f.readlines()

    report_name = report_path.stem
    metrics = {
        "report": report_name,
        "total_images": 0,
        "with_detections": 0,
        "no_detections": 0,
        "total_detections": 0,
        "detection_rate": 0.0,
        "images_path": "",
    }

    species_counts = {}

    for i, line in enumerate(lines):
        if "Images Directory:" in line:
            metrics["images_path"] = line.strip().split("Images Directory:")[-1].strip()

        elif "Total images processed:" in line:
            metrics["total_images"] = int(int_match.search(line).group())

        elif "Images with detections:" in line:
            metrics["with_detections"] = int(int_match.search(line).group())

        elif "Images with no detections:" in line:
            metrics["no_detections"] = int(int_match.search(line).group())

        elif "Total detections across all images:" in line:
            metrics["total_detections"] = int(int_match.search(line).group())

        elif line.strip().endswith(")") and ":" in line:
            try:
                species, value = line.strip().split(":")
                count = int(species.strip().split("(")[0].strip().split()[-1]) if "(" in species else int(value.strip().split()[0])
                species = species.strip().split(":")[0]
                species_counts[species] = count
                all_species.add(species)
            except Exception:
                continue

    if metrics["total_images"]:
        metrics["detection_rate"] = round(metrics["with_detections"] / metrics["total_images"], 4)

    summary_data.append(metrics)
    for sp, count in species_counts.items():
        species_matrix[sp][report_name] = count

# === Write Summary CSV === #
summary_headers = ["report", "images_path", "total_images", "with_detections", "no_detections", "total_detections", "detection_rate"]

with open(summary_csv, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=summary_headers)
    writer.writeheader()
    for row in summary_data:
        writer.writerow(row)

print(f"✅ Saved: {summary_csv}")

# === Write Species CSV === #
sorted_species = sorted(all_species)
sorted_reports = sorted([r["report"] for r in summary_data])

with open(species_csv, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["species"] + sorted_reports)
    for species in sorted_species:
        row = [species]
        for report in sorted_reports:
            row.append(species_matrix[species].get(report, 0))
        writer.writerow(row)

print(f"✅ Saved: {species_csv}")

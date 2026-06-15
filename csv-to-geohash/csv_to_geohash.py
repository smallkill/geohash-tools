#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add a geohash column to GPS CSV(s).

Reads one CSV file or a whole directory of CSVs (the Taiwan accident-data
layout: col0=time, col1=city+district, col4=longitude, col5=latitude),
encodes a geohash for each row, sorts by city/district, and writes a single
combined CSV: Longitude,Latitude,Geohash,Time,City,District.

Example:
    python3 csv_to_geohash.py -i ./raw_csvs -o out.csv -p 12
    python3 csv_to_geohash.py -i one_file.csv -o out.csv
"""
import argparse
import csv
import os
import sys

import geohash

OUT_HEADER = ["Longitude", "Latitude", "Geohash", "Time", "City", "District"]


def rows_from_csv(path: str, precision: int):
    """Yield output rows for a single source CSV (skips its header)."""
    # utf-8-sig tolerates a BOM (Excel exports); rows with bad lat/lon are skipped.
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        for row in reader:
            if len(row) < 6 or not row[5] or not row[4]:
                continue
            time_, place = row[0], row[1]
            lon, lat = row[4], row[5]
            try:
                gh = geohash.encode(float(lat), float(lon), precision)
            except (ValueError, TypeError):
                print(f"  skip (bad lat/lon): {row[:6]}", file=sys.stderr)
                continue
            yield {
                "lon": lon, "lat": lat, "geohash": gh, "time": time_,
                "city": place[:3], "district": place[3:6],
            }


def collect(input_path: str, precision: int) -> list:
    if os.path.isdir(input_path):
        out = []
        for name in sorted(os.listdir(input_path)):
            fp = os.path.join(input_path, name)
            if os.path.isfile(fp) and name.lower().endswith(".csv"):
                print(f"reading {fp}", file=sys.stderr)
                out.extend(rows_from_csv(fp, precision))
        return out
    return list(rows_from_csv(input_path, precision))


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Add geohash column to GPS CSV(s).")
    p.add_argument("-i", "--in", dest="src", required=True, help="input CSV file or directory")
    p.add_argument("-o", "--out", dest="dst", required=True, help="output CSV")
    p.add_argument("-p", "--precision", type=int, default=12, help="geohash precision (default 12)")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if not os.path.exists(args.src):
        print(f"error: input not found: {args.src}", file=sys.stderr)
        return 1

    data = collect(args.src, args.precision)
    data.sort(key=lambda d: (d["city"], d["district"]))
    print(f"total data: {len(data)}", file=sys.stderr)

    with open(args.dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(OUT_HEADER)
        for d in data:
            writer.writerow([d["lon"], d["lat"], d["geohash"], d["time"], d["city"], d["district"]])
    print(f"wrote {len(data)} row(s) -> {args.dst}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Proximity filter — pick rows near a target point using geohash cells.

Reads a geohashed CSV (the output of ../csv-to-geohash: columns
Longitude,Latitude,Geohash,Time,City,District) and writes out only the rows
that fall in the same geohash cell as a target GPS point, where the cell size
is chosen from a radius in metres.

Example:
    python3 filter_nearby.py -i accidents_geohash.csv -o near.csv \
        --lat 23.971980 --lon 120.977840 --meter 4000
"""
import argparse
import csv
import sys

from geohash_util import GeohashUtil

HEADER = ["Longitude", "Latitude", "Geohash", "Time", "City", "District"]


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Filter geohashed CSV rows near a point.")
    p.add_argument("-i", "--in", dest="src", required=True, help="geohashed input CSV")
    p.add_argument("-o", "--out", dest="dst", required=True, help="output CSV")
    p.add_argument("--lat", type=float, required=True, help="target latitude")
    p.add_argument("--lon", type=float, required=True, help="target longitude")
    p.add_argument("--meter", type=float, default=4000, help="search radius (m)")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    gh = GeohashUtil()
    precision = gh.precision_for_meter(args.meter)
    target = gh.encode(args.lat, args.lon, precision)

    kept = []
    with open(args.src, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        for row in reader:
            if len(row) < 3 or not row[2]:
                continue
            if gh.same_cell(row[2], target, precision):
                kept.append(row)

    with open(args.dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(kept)

    print(f"target cell {target} (precision {precision}) — kept {len(kept)} row(s) -> {args.dst}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

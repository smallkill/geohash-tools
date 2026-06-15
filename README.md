# geohash-tools

Small Python utilities for turning GPS points into geohashes and doing simple
geohash-based proximity filtering. Built around Taiwan traffic-accident GPS
data, but the tools are generic.

| Tool | Folder | What it does |
|------|--------|--------------|
| **CSV → geohash** | [`csv-to-geohash/`](csv-to-geohash/) | Add a geohash column to a GPS CSV (or a whole folder of them). |
| **Proximity filter** | [`proximity-filter/`](proximity-filter/) | Keep only the rows that fall in the same geohash cell as a target point, for a given radius. |

Typical pipeline:

```bash
# 1) annotate raw GPS CSVs with geohashes
python3 csv-to-geohash/csv_to_geohash.py -i ./raw -o accidents_geohash.csv

# 2) find rows within ~4 km of a point
python3 proximity-filter/filter_nearby.py -i accidents_geohash.csv -o near.csv \
    --lat 23.971980 --lon 120.977840 --meter 4000
```

## Install

```bash
pip install -r requirements.txt   # python-geohash
```

## Origin

Consolidated from three older repos (`csv_gps_to_geohash`, `co_pilot_geohash`,
and the `co-pilot` umbrella that wired them as submodules). The proximity tool
no longer depends on numpy/pandas (a 12-row lookup table replaced the DataFrame).

# proximity-filter

Keep only the rows near a target point, using geohash cells.

- `geohash_util.py` — small geohash helper (encode by precision or by physical
  cell size, neighbours, same-cell test). Pure Python + `python-geohash`
  (no numpy/pandas).
- `filter_nearby.py` — CLI that reads a geohashed CSV (output of
  `../csv-to-geohash`) and writes the rows sharing the target point's cell.

## Usage

```bash
python3 filter_nearby.py -i accidents_geohash.csv -o near.csv \
    --lat 23.971980 --lon 120.977840 --meter 4000
```

The `--meter` radius picks the geohash precision (coarsest cell ≥ that size on
both sides), then rows sharing that cell prefix are kept.

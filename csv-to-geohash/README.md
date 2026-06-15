# csv-to-geohash

Add a `Geohash` column to GPS CSV data.

Reads one CSV or an entire directory of CSVs (layout: `col0=time`,
`col1=city+district`, `col4=longitude`, `col5=latitude`), encodes a geohash per
row, sorts by city/district, and writes a combined CSV:
`Longitude,Latitude,Geohash,Time,City,District`.

## Usage

```bash
python3 csv_to_geohash.py -i ./raw_csvs -o out.csv -p 12   # folder
python3 csv_to_geohash.py -i one_file.csv -o out.csv       # single file
```

`-p/--precision` is the geohash length (default 12). Rows without lat/lon are skipped.

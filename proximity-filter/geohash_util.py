#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Small geohash helper: encode by precision or by physical cell size, list
neighbours, and test whether two geohashes fall in the same cell.

Pure Python + python-geohash (the original used pandas only for a 12-row
lookup table — removed, so there's no numpy/pandas dependency any more).
"""
import geohash

# Approximate geohash cell size (metres) at precision 1..12.
_LENGTH_M = [5009400, 1252300, 156500, 39100, 4900, 1200,
             152.9, 38.2, 4.8, 1.2, 0.149, 0.0037]
_WIDTH_M = [4992600, 624100, 156000, 19500, 4900, 609.4,
            152.4, 19, 4.8, 0.595, 0.0149, 0.0019]


class GeohashUtil:
    def __init__(self, precision: int = 12):
        self.precision = precision

    def encode(self, lat: float, lon: float, precision: int = None) -> str:
        return geohash.encode(lat, lon, precision or self.precision)

    def neighbors(self, hashcode: str) -> list:
        return geohash.neighbors(hashcode)

    @staticmethod
    def precision_for_meter(meter: float) -> int:
        """Coarsest precision whose cell is >= `meter` on both sides
        (floored at 1 so an absurdly large radius can't yield precision 0)."""
        return max(1, sum(1 for length, width in zip(_LENGTH_M, _WIDTH_M)
                          if length >= meter and width >= meter))

    def encode_by_meter(self, lat: float, lon: float, meter: float) -> str:
        return geohash.encode(lat, lon, self.precision_for_meter(meter))

    @staticmethod
    def same_cell(hash_a: str, hash_b: str, precision: int) -> bool:
        """True if both geohashes share the same `precision`-length prefix."""
        if len(hash_a) < precision or len(hash_b) < precision:
            return False
        return hash_a[:precision] == hash_b[:precision]

from enum import IntFlag
"""
This module exports the fuzzy candle enums for use from Python.

The enums are defined in the .pxd file for use in Cython code,
and this .pyx file makes them available to Python code.
"""

__all__ = [
    "CandleDirection",
    "CandleSize",
    "CandleBodySize",
    "CandleWickSize",
]


class CandleBodySize(IntFlag):
    BODY_NONE = 0
    BODY_SMALL = 1
    BODY_MEDIUM = 2
    BODY_LARGE = 3
    BODY_TREND = 4


class CandleDirection(IntFlag):
    DIRECTION_BEAR = -1
    DIRECTION_NONE = 0
    DIRECTION_BULL = 1


class CandleSize(IntFlag):
    SIZE_NONE = 0
    SIZE_VERY_SMALL = 1
    SIZE_SMALL = 2
    SIZE_MEDIUM = 3
    SIZE_LARGE = 4
    SIZE_VERY_LARGE = 5
    SIZE_EXTREMELY_LARGE = 6


class CandleWickSize(IntFlag):
    WICK_NONE = 0
    WICK_SMALL = 1
    WICK_MEDIUM = 2
    WICK_LARGE = 3

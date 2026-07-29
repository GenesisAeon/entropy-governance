"""Entropy-Governance — S∝A vs S∝V duality, entropic pricing, CREP and Tesseract time-slices."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _version

try:
    __version__ = _version("entropy-governance")
except PackageNotFoundError:  # pragma: no cover - not installed, e.g. running from source
    __version__ = "0.0.0+unknown"

__author__ = "GenesisAeon Team"

from .core import crep, duality_factor, entropy_price
from .entropy_table_bridge import EntropyTableBridge
from .tesseract import TesseractSlice

__all__ = [
    "__version__",
    "entropy_price",
    "crep",
    "duality_factor",
    "EntropyTableBridge",
    "TesseractSlice",
]

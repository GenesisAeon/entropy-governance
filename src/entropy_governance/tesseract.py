"""Tesseract time-slices for 4-D governance simulation."""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------------
# implosive-genesis presence detection
# ---------------------------------------------------------------------------
#
# ``implosive_genesis.chronology.ChronologyValidator`` shares a class name
# with the validator below but is not a drop-in replacement: its
# ``validate()`` takes no arguments and checks that package's own fixed set
# of 10 internal chronology parts, not an arbitrary strictly-increasing
# array. There is no real integration point between the two, so this module
# always uses its own validation logic; ``has_implosive_genesis`` only
# reports whether the sibling package is importable.

try:
    import implosive_genesis  # noqa: F401  # type: ignore[import-not-found]

    _HAS_IMPLOSIVE_GENESIS = True
except ModuleNotFoundError:
    _HAS_IMPLOSIVE_GENESIS = False


class _ChronologyValidator:
    """Ensures generated time slices are strictly increasing."""

    def validate(self, slices: np.ndarray) -> None:
        if len(slices) > 1 and not np.all(np.diff(slices) > 0):
            raise ValueError("Time slices must be strictly increasing.")


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


class TesseractSlice:
    """4-D hypercube time-slices for governance simulation.

    Each call to :meth:`slice` generates *n_steps* evenly-spaced time points
    starting at *t_start* with step *dt*.  The resulting array is validated
    via :class:`_ChronologyValidator`, which checks that the slices are
    strictly increasing.

    Args:
        dt: Time step between consecutive slices (default 0.1).
    """

    def __init__(self, dt: float = 0.1) -> None:
        if dt <= 0:
            raise ValueError(f"dt must be positive, got {dt}")
        self.dt = dt
        self._validator = _ChronologyValidator()

    @property
    def has_implosive_genesis(self) -> bool:
        """True when the implosive-genesis back-end is active."""
        return _HAS_IMPLOSIVE_GENESIS

    def slice(self, t_start: float, n_steps: int = 4) -> np.ndarray:
        """Generate a 1-D array of *n_steps* time points.

        Args:
            t_start: Starting time.
            n_steps: Number of slices to generate (default 4, minimum 1).

        Returns:
            1-D numpy array of shape ``(n_steps,)``.

        Raises:
            ValueError: If *n_steps* < 1.
        """
        if n_steps < 1:
            raise ValueError(f"n_steps must be >= 1, got {n_steps}")
        slices = np.array([t_start + i * self.dt for i in range(n_steps)])
        self._validator.validate(slices)
        return slices

    def multi_slice(self, t_starts: list[float], n_steps: int = 4) -> np.ndarray:
        """Generate a 2-D array of time slices for multiple origins.

        Args:
            t_starts: List of starting time values.
            n_steps:  Number of steps per origin.

        Returns:
            2-D numpy array of shape ``(len(t_starts), n_steps)``.
        """
        return np.array([self.slice(t, n_steps) for t in t_starts])

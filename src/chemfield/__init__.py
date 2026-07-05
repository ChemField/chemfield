"""ChemField: open-source stack for hydrometallurgy and leaching data.

Signed composition records, mass-balance validation, leaching benchmarks.
"""

from chemfield.massbalance import closure, is_closed

__version__ = "0.0.1"
__all__ = ["closure", "is_closed", "__version__"]

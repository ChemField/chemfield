import math

import pytest

import chemfield


def test_version():
    assert chemfield.__version__


def test_closure_sums():
    assert chemfield.closure({"SiO2": 60.0, "Al2O3": 20.0, "LOI": 20.0}) == 100.0


def test_is_closed_within_tolerance():
    assert chemfield.is_closed({"SiO2": 60.2, "Al2O3": 20.0, "LOI": 20.0})
    assert not chemfield.is_closed({"SiO2": 50.0, "Al2O3": 20.0, "LOI": 20.0})


@pytest.mark.parametrize("bad", [-1.0, float("nan"), float("inf")])
def test_invalid_values_rejected(bad):
    with pytest.raises(ValueError):
        chemfield.closure({"X": bad})

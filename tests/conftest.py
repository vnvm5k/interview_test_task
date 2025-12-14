import pytest
from car import Car
from track import Track


@pytest.fixture
def car():
    return Car(7)


@pytest.fixture
def track():
    return Track(20, 3)

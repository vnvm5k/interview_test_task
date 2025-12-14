import pytest

from car import Car

class TestCar:

    def test_empty_tank(self, car):
        assert car.remaining_fuel() == 0

    def test_fill_up(self, car):
        car.fill_up(30)
        car.fill_up(60)
        assert car.remaining_fuel() == 90

    def test_drive(self, car):
        car.fill_up(90)
        car.drive(200)
        car.drive(400)
        assert car.remaining_fuel() == 48

    def test_drive_with_float_distance(self, car):
        car.fill_up(10)
        car.drive(37.5)

        expected = 10 - 7 * (37.5 / 100)
        remaining = car.remaining_fuel()
        assert abs(remaining - expected) < 1e-6

    def test_empty_fill_up(self, car):
        car.fill_up(90)
        car.fill_up(0)
        assert car.remaining_fuel() == 90

    @pytest.mark.parametrize("liters", [-1, -0.1])
    def test_incorrect_fill_up(self, car, liters):
        car.fill_up(10)
        with pytest.raises(ValueError):
            car.fill_up(liters)
        assert car.remaining_fuel() == 10

    def test_not_enough_fuel(self, car):
        car.fill_up(10)
        with pytest.raises(RuntimeError):
            car.drive(10000)
        assert car.remaining_fuel() == 10

    @pytest.mark.parametrize("fuel_consumption", [-1, -0.1, 0])
    def test_incorrect_fuel_consumption(self, fuel_consumption):
        with pytest.raises(ValueError):
            Car(fuel_consumption)

    @pytest.mark.parametrize("distance", [-1, -0.1, 0])
    def test_incorrect_distance(self, car, distance):
        car.fill_up(30)
        with pytest.raises(ValueError):
            car.drive(distance)
        assert car.remaining_fuel() == 30


import pytest

from track import Track

class TestTrack:

    def test_empty_tank(self, track):
        assert track.remaining_fuel() == 0

    def test_fill_up(self, track):
        track.fill_up(250)
        track.fill_up(54)
        assert track.remaining_fuel() == 304

    def test_drive(self, track):
        track.fill_up(300)
        track.drive(200)
        track.drive(300)
        assert track.remaining_fuel() == 0

    def test_track_drive_with_float_distance(self, track):
        track.fill_up(500)
        track.drive(125.5)

        expected = 500 - 20 * 3 * (125.5 / 100)
        remaining = track.remaining_fuel()
        assert abs(remaining - expected) < 1e-6

    def test_empty_fill_up(self, track):
        track.fill_up(0)
        assert track.remaining_fuel() == 0

    @pytest.mark.parametrize("liters", [-1, -0.1])
    def test_incorrect_fill_up(self, track, liters):
        track.fill_up(10)
        with pytest.raises(ValueError):
            track.fill_up(liters)
        assert track.remaining_fuel() == 10

    def test_not_enough_fuel(self, track):
        track.fill_up(10)
        with pytest.raises(RuntimeError):
            track.drive(10000)
        assert track.remaining_fuel() == 10

    @pytest.mark.parametrize("trailers", [0, -1])
    def test_incorrect_trailers_number(self, trailers):
        with pytest.raises(ValueError):
            Track(10, trailers)

    @pytest.mark.parametrize("fuel_consumption", [-1, -0.1, 0])
    def test_incorrect_fuel_consumption(self, fuel_consumption):
        with pytest.raises(ValueError):
            Track(fuel_consumption, 2)

    @pytest.mark.parametrize("distance", [-1, -0.1, 0])
    def test_incorrect_distance(self, track, distance):
        track.fill_up(10)
        with pytest.raises(ValueError):
            track.drive(distance)
        assert track.remaining_fuel() == 10
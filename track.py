from vehicle import Vehicle

class Track(Vehicle):
    def __init__(self, fuel_consumption: float, trailers: int):
        self._fuel_consumption = fuel_consumption
        self._trailers = trailers
        self._tank = 0

        if self._fuel_consumption <= 0:
            raise ValueError("Incorrect fuel consumption input")

        if self._trailers < 1:
            raise ValueError("The number of trailers cannot be less than 1")

    def fill_up(self, liters: int):
        if liters < 0:
            raise ValueError("Incorrect liters input. Value should be positive")
        self._tank += liters

    def drive(self, distance: float):
        if distance <= 0:
            raise ValueError("Incorrect distance input. Value should be positive")
        consumption = (self._fuel_consumption * (distance/100)) * self._trailers
        if consumption > self._tank:
            raise RuntimeError("Not enough fuel")
        self._tank -= consumption

    def remaining_fuel(self) -> float:
        return self._tank
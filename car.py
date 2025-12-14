from vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, fuel_consumption: float):
        if fuel_consumption <= 0:
            raise ValueError("Fuel consumption must be positive")
        self._fuel_consumption = fuel_consumption
        self._tank = 0


    def fill_up(self, liters: int):
        if liters < 0:
            raise ValueError("Incorrect liters input. Value should be positive")
        self._tank += liters

    def drive(self, distance: float):
        if distance <= 0:
            raise ValueError("Incorrect distance input. Value should be positive")
        consumption = self._fuel_consumption * (distance/100)
        if consumption > self._tank:
            raise RuntimeError("Not enough fuel")
        self._tank -= consumption

    def remaining_fuel(self) -> float:
        return self._tank
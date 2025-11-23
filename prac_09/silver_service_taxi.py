from prac_09.taxi import Taxi

class SilverServiceTaxi(Taxi):
    flagfall = 4.50

    def __init__(self, name, fuel, price_per_km, fanciness):
        super().__init__(name, fuel, price_per_km)
        self.fanciness = float(fanciness)
        self.current_fare_distance = 0

    def __str__(self):
        return f"{super().__str__()} plus flagfall of {self.flagfall}"

    def get_fare(self):
        """Return the price for the taxi trip."""
        return (self.price_per_km * self.current_fare_distance * self.fanciness) + self.flagfall

    def start_fare(self):
        """Begin a new fare."""
        self.current_fare_distance = 0
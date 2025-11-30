from prac_09.silver_service_taxi import SilverServiceTaxi
print("Test Taxi:")
taxi = SilverServiceTaxi("Taxi", 100, 2)

print(taxi)
taxi.drive(18)
fare = taxi.get_fare()

print(f"Fare: ${fare}")
from prac_09.silver_service_taxi import SilverServiceTaxi
print("Check Car:")
my_car = SilverServiceTaxi("Hummer", 200, 4.92, 4)
print(my_car)

print("Test Taxi:")
taxi = SilverServiceTaxi("Taxi", 100, 1.23, 2)

print(taxi)
taxi.drive(18)
fare = taxi.get_fare()

print(f"Fare: ${fare}")
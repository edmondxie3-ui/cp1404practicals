from prac_09.silver_service_taxi import SilverServiceTaxi
from prac_09.taxi import Taxi

taxis = [Taxi("Prius", 100), SilverServiceTaxi("Limo", 100, 2), SilverServiceTaxi("Hummer", 200, 4)]

print("Lets drive!")
print("q)uit, c)hoose taxi, d)rive")
choice = input(">>> ").lower()
while choice != 'q':
    if choice == 'd':

    elif choice == 'c':

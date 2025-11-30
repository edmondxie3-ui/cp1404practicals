from prac_09.silver_service_taxi import SilverServiceTaxi
from prac_09.taxi import Taxi

taxis = [Taxi("Prius", 100), SilverServiceTaxi("Limo", 100, 2), SilverServiceTaxi("Hummer", 200, 4)]
total_bill = 0
current_taxi = None

print("Let's drive!")
print("q)uit, c)hoose taxi, d)rive")

menu_choice = input(">>> ").lower()
while menu_choice != 'q':
    if menu_choice == 'd':
        if current_taxi:
            drive_distance = int(input("Drive how far? "))
            distance_driven = current_taxi.drive(drive_distance)
            fare = current_taxi.get_fare()
            total_bill += fare
            print(f"Your {current_taxi.name} trip cost you ${fare:.2f}")
        else:
            print("You need to choose a taxi before you can drive")
    elif menu_choice == 'c':
        print("Taxis available: ")
        for number, taxi in enumerate(taxis):
            print(f"{number} - {taxi}")
        taxi_choice = int(input("Choose taxi: "))
        if 0 <= taxi_choice < len(taxis):
            current_taxi = taxis[taxi_choice]
            current_taxi.start_fare()
            print(f"You chose {current_taxi.name}")
        else:
            print("Invalid taxi choice")
    else:
        print("Invalid option")

    print(f"Bill to date: {total_bill:.2f}")
    print("q)uit, c)hoose taxi, d)rive")
    menu_choice = input(">>> ").lower()

print(f"Total trip cost: ${total_bill:.2f}")
print("Taxis are now: ")
for number, taxi in enumerate(taxis):
    print(f"{number} - {taxi}")
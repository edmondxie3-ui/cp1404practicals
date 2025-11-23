from prac_09.unreliable_car import UnreliableCar

print("Car check")
my_first_car = UnreliableCar("First Car", 100, 30)
print(my_first_car)

my_second_car = UnreliableCar("Second Car", 100, 70)
print(my_second_car)


print("Reliability of 30:")
while my_first_car.fuel > 0:
    my_first_car.drive(20)
    print(my_first_car)

print("Reliability of 70:")
while my_second_car.fuel > 0:
    my_second_car.drive(20)
    print(my_second_car)

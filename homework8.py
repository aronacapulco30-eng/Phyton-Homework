print("Welcome to the Dealership")
print("Due to the Iranian Oil Crisis, we may have less cars")
print("We have 3 options for your car; EV, Hybrid, Gas ")

print("Vehicle Choice:")
print("1. 2018 Mitsubishi Outlander")
print("2. 2017 Toyota Camry")
print("3. 2024 Honda Jazz")
print("4. 2019 Hyundai Tucson")


car_type = int(input("From those 4 options, decide"))

if car_type == 1:
    print("You have chosen a 2018 Mitsubishi Outlander")
    print("Mileage: 7723 km")
    print("Best in: Efficienicy, not even a Litre needed for 1 km")

elif car_type == 2:
    print("You have chosen a 2017 Toyota Camry")
    print("Mileage: 5678 km")
    print("Best in: Perseverance (well maintained ones can last 15 to 20 yrs)")

elif car_type == 3:
    print("You have chosen a 2024 Honda Jazz")
    print("Mileage: 8456 km")
    print("Best in: Seating (18 configurations)")

elif car_type == 4:
    print("You have chosen a 2019 Hyndai Tucson")
    print("Mileage: 9346 km")
    print("Best in: Trunk Capacity")

else:
    print("We don't have any more options")

car_power = int(input("1,Ev, 2.Gas, 3.Hybrid: Choose which one"))

print("Your product is a", car_type, car_power)
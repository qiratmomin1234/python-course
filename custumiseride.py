print ("select your ride type:")
print ("1. Bike")
print ("2. Car")
print ("3. Bus")
ride_type = input ("Enter the number corresponding to your choice (1, 2, or 3): ")

if ride_type == "1":
    print ("You have selected Bike.")
    print ("Please select your bike type:")
    print ("1. Sports Bike")
    print ("2. Cruiser Bike")
    bike_type = input ("Enter the number corresponding to your choice (1 or 2): ")
    
    if bike_type == "1":
        print ("You have selected Sports Bike.")
    elif bike_type == "2":
        print ("You have selected Cruiser Bike.")
    else:
        print ("Invalid selection for bike type.")
elif ride_type == "2":
    print ("You have selected Car.")
    print ("Please select your car type:")
    print ("1. Sedan")
    print ("2. SUV")
    car_type = input ("Enter the number corresponding to your choice (1 or 2): ")
    
    if car_type == "1":
        print ("You have selected Sedan.")
    elif car_type == "2":
        print ("You have selected SUV.")
    else:
        print ("Invalid selection for car type.")
elif ride_type == "3":
    print ("You have selected Bus.")
else:
    print ("Invalid selection for ride type.")
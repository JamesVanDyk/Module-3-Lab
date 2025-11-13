#James Van Dyk
#Module 3 Lab.py
#The program takes user input for a car's details and displays the list of info back to the user

class Vehicle:

    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
        self.vehicle_type = "car"
#Vehicle class with vehicle type attribute

class Automobile(Vehicle):
    #subclass of Vehicle with additional attributes

    def __init__(self, year, make, model, doors, roof, vehicle_type = "car"):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof
    
    def display_vehicle_info(self):
        print("--------------------------------------------------------")
        print(f"Vehicle Type: {self.vehicle_type}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of Doors: {self.doors}")
        print(f"Roof Type: {self.roof}")
    #method to display vehicle information

year = int(input("Enter the year of the car: "))
make = input("Enter the make of the car: ")
model = input("Enter the model of the car: ")
doors = int(input("Enter the number of doors on the car (2 or 4): "))
roof = input("Enter the type of roof (solid or sunroof): ")
#User input for car details

my_car = Automobile(year, make, model, doors, roof)
my_car.display_vehicle_info()
#creates an Automobile object and runs the display_vehicle_info method




    
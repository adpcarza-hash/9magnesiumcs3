class Car(): #creates a class called Car
    def move(self): #defines a method called move
        print("Car drives on the road.") #prints a message 

class Boat(): #creates class "Boat"
    def move(self): #defines a method called move
        print("Boat sails on water.") #prints a different message than the Car class

class Drone(): #creates class named Drone
    def move(self): #defines a method called move
        print("The drone flies in the sky.") #prints a different message than the Car and Boat classes

def start_trip(vehicle): #defines a function called start_trip that takes a parameter called vehicle
    vehicle.move() #calls the move method
    
car = Car() #creates an instance of the Car class
boat = Boat() #creates an instance of the Boat class
drone = Drone() #creates an instance of the Drone class

start_trip(car) #calls the start_trip function with the car instance
start_trip(boat) #calls the start_trip function with the boat instance
start_trip(drone) #calls the start_trip function with the drone instance

class Vehicle :
    def __init__(self , max_speed , mileage ):
        self.max_speed = max_speed
        self.mileage = mileage

ModelX = Vehicle(240 , 18)
print("Vehicle max speed : " , ModelX.max_speed )
print("Vehicle mileage :" , ModelX.mileage)
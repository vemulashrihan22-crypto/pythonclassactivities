class vehicle:
    def __init__(self,maxspeed,mileage):
        self.mileage=mileage
        self.maxspeed=maxspeed
    def display(self):
       print("wear seatbelts.drive carefully.")
class bus(vehicle):
    def __init__(self,color,brand,maxspeed,mileage):
     self.color=color 
     self.brand=brand
     vehicle.__init__(self,maxspeed,mileage)

    
    

b=bus("aquamarine","lamborghini",500,40)
print(b.maxspeed)
print(b.mileage)
print(b.color)
print(b.brand)
b.display()
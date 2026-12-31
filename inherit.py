class vehicle:
    def __init__(self,maxspeed,mileage):
        self.mileage=mileage
        self.maxspeed=maxspeed

class bus(vehicle):
    pass
obj=vehicle(300,40)
print(obj.maxspeed)
print(obj.mileage)
b=bus(200,10)
print(b.maxspeed)
print(b.mileage)
        
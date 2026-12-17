class vehicle:
    def __init__(self,maxspeed,mileage,name):
        self.carmaxspeed=maxspeed
        self.carmileage=mileage
        self.carname=name
obj=vehicle(460,20,"Appolo 480")
print(obj.carmileage)
print(obj.carmaxspeed)
print(obj.carname)
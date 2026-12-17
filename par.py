class parrot:
    species="bird"
    def __init__(self,name,age):
        self.birdname=name
        self.birdage=age
obj=parrot("tung tung sahur",67)
print(obj.birdname)
print(obj.birdage)
print(obj.species)
tung=parrot("ta ta ta sahur",76)
print(tung.birdname)
print(tung.birdage)
print(tung.species)

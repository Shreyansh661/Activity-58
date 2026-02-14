class vehicle:

    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
bmw = vehicle(120,"15km per Liter")
honda = vehicle(111,"14km per Liter")
print("The max speed of a bmw is ",bmw.max_speed)
print("The milage of a bmw is ",bmw.mileage)
print()
print("The max speed of a honda is ",honda.max_speed)
print("The milage of a honda is ",honda.mileage)
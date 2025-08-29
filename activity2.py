class Vehicle:
    def move(self):
        return "Vehicle is moving..."


class Car(Vehicle):
    def move(self):
        return "🚗 Driving on the road"


class Plane(Vehicle):
    def move(self):
        return "✈️ Flying in the sky"


class Boat(Vehicle):
    def move(self):
        return "⛵ Sailing on water"


vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())

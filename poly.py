# Base class for Vehicle
class Vehicle:
    def __init__(self, name, speed):
        self._name = name  # Encapsulated attribute
        self._speed = speed  # Encapsulated attribute

    # Method to be overridden by derived classes (polymorphism)
    def move(self):
        raise NotImplementedError("Subclasses must implement move() method")

    # Method to display vehicle information
    def display_info(self):
        return f"Vehicle: {self._name}, Speed: {self._speed} mph"

    # Getter for name (encapsulation)
    @property
    def name(self):
        return self._name

    # Getter and setter for speed with validation (encapsulation)
    @property
    def speed(self):
        return self._speed

    @speed.setter
    def speed(self, value):
        if value < 0:
            raise ValueError("Speed cannot be negative!")
        self._speed = value

# Derived class for Car
class Car(Vehicle):
    def __init__(self, name, speed, fuel_type):
        super().__init__(name, speed)
        self._fuel_type = fuel_type  # Additional attribute for Car

    # Override move method (polymorphism)
    def move(self):
        return f"{self._name} is driving on the road at {self._speed} mph using {self._fuel_type} fuel 🚗"

    # Additional method specific to Car
    def honk(self):
        return f"{self._name} honks: Beep Beep!"

# Derived class for Plane
class Plane(Vehicle):
    def __init__(self, name, speed, altitude):
        super().__init__(name, speed)
        self._altitude = altitude  # Additional attribute for Plane

    # Override move method (polymorphism)
    def move(self):
        return f"{self._name} is flying in the sky at {self._speed} mph at {self._altitude} feet ✈️"

    # Additional method specific to Plane
    def land(self):
        return f"{self._name} is landing safely!"

# Example usage
if __name__ == "__main__":
    # Create a car
    car = Car("Sports Car", 120, "Gasoline")
    print(car.display_info())
    print(car.move())
    print(car.honk())

    # Create a plane
    plane = Plane("Jet Plane", 500, 30000)
    print(plane.display_info())
    print(plane.move())
    print(plane.land())

    # Demonstrate polymorphism
    vehicles = [car, plane]
    print("\nPolymorphism in action:")
    for vehicle in vehicles:
        print(vehicle.move())

    # Demonstrate encapsulation
    try:
        car.speed = -10  # Should raise an error
    except ValueError as e:
        print(e)
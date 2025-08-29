# Base class for a Superhero
class Superhero:
    def __init__(self, name, power_level, secret_identity):
        self._name = name  # Encapsulated attribute
        self._power_level = power_level  # Encapsulated attribute
        self._secret_identity = secret_identity  # Encapsulated attribute
        self._abilities = []  # Private list to store abilities

    # Method to add an ability
    def add_ability(self, ability):
        self._abilities.append(ability)
        return f"{self._name} gained the ability: {ability}"

    # Method to use powers (can be overridden by derived classes)
    def use_power(self):
        if not self._abilities:
            return f"{self._name} has no abilities to use!"
        return f"{self._name} uses {', '.join(self._abilities)} with power level {self._power_level}!"

    # Method to display superhero information
    def display_info(self):
        return f"Superhero: {self._name}, Power Level: {self._power_level}, Secret Identity: {self._secret_identity}"

    # Getter for name (encapsulation)
    @property
    def name(self):
        return self._name

    # Setter for power_level with validation (encapsulation)
    @property
    def power_level(self):
        return self._power_level

    @power_level.setter
    def power_level(self, value):
        if value < 0:
            raise ValueError("Power level cannot be negative!")
        self._power_level = value

# Derived class for a Flying Superhero
class FlyingSuperhero(Superhero):
    def __init__(self, name, power_level, secret_identity, flight_speed):
        super().__init__(name, power_level, secret_identity)
        self._flight_speed = flight_speed  # Additional attribute for flying superheroes
        self.add_ability("Flight")  # Automatically add Flight ability

    # Override use_power to include flight-specific behavior (polymorphism)
    def use_power(self):
        base_message = super().use_power()
        return f"{base_message} Soaring at {self._flight_speed} mph!"

    # Additional method specific to FlyingSuperhero
    def fly_to_location(self, location):
        return f"{self._name} flies to {location} at {self._flight_speed} mph!"

    # Getter for flight_speed (encapsulation)
    @property
    def flight_speed(self):
        return self._flight_speed

    # Setter for flight_speed with validation
    @flight_speed.setter
    def flight_speed(self, value):
        if value < 0:
            raise ValueError("Flight speed cannot be negative!")
        self._flight_speed = value

# Example usage
if __name__ == "__main__":
    # Create a regular superhero
    hero = Superhero("Thunderbolt", 80, "Alex Smith")
    hero.add_ability("Super Strength")
    hero.add_ability("Lightning Blast")
    print(hero.display_info())
    print(hero.use_power())

    # Create a flying superhero
    flying_hero = FlyingSuperhero("Sky Guardian", 95, "Emma Jones", 300)
    flying_hero.add_ability("X-Ray Vision")
    print(flying_hero.display_info())
    print(flying_hero.use_power())
    print(flying_hero.fly_to_location("Metropolis"))

    # Demonstrate encapsulation
    try:
        flying_hero.power_level = -10  # Should raise an error
    except ValueError as e:
        print(e)

    # Update flight speed
    flying_hero.flight_speed = 400
    print(flying_hero.fly_to_location("Gotham"))
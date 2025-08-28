# 1. Base Class: Superhero
class Superhero:
    """
    A base class representing a superhero.
    Attributes:
        name (str): The superhero's name.
        alter_ego (str): The superhero's secret identity.
        power_level (int): A numerical value representing the superhero's power.
    """

    def __init__(self, name, alter_ego, power_level):
        """
        Constructor to initialize a new Superhero object.
        """
        self.name = name
        self.alter_ego = alter_ego
        self.power_level = power_leveL
        print(f"A new hero has been created: {self.name}")

    def display_info(self):
        """
        A method to display the superhero's information.
        """
        print(f"--- Hero Profile ---")
        print(f"Name: {self.name}")
        print(f"Alter Ego: {self.alter_ego}")
        print(f"Power Level: {self.power_level}")

    def special_ability(self):
        """
        A generic special ability method.
        This will be overridden by child classes (Polymorphism).
        """
        print(f"{self.name} uses a generic ability.")


# 2. Inheritance: Child Classes
class FlyingSuperhero(Superhero):
    """
    A child class representing a superhero with the ability to fly.
    Inherits from the Superhero class.
    """

    def __init__(self, name, alter_ego, power_level, max_flight_speed):
        """
        Constructor for a FlyingSuperhero, calling the parent constructor.
        """
        super().__init__(name, alter_ego, power_level)
        self.max_flight_speed = max_flight_speed

    def special_ability(self):
        """
        Overridden method for a flying ability (Polymorphism).
        """
        print(f"{self.name} is flying through the sky at {self.max_flight_speed} mph!")


class SuperStrengthHero(Superhero):
    """
    A child class representing a superhero with super strength.
    Inherits from the Superhero class.
    """

    def __init__(self, name, alter_ego, power_level, lifting_capacity):
        """
        Constructor for a SuperStrengthHero, calling the parent constructor.
        """
        super().__init__(name, alter_ego, power_level)
        self.lifting_capacity = lifting_capacity

    def special_ability(self):
        """
        Overridden method for a super strength ability (Polymorphism).
        """
        print(f"{self.name} lifts a car weighing {self.lifting_capacity} tons with ease!")


# Assignment 2: Polymorphism Challenge!

# 3. Polymorphism Challenge
class Vehicle:
    """A base class for vehicles."""
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Car(Vehicle):
    """A Car vehicle."""
    def move(self):
        print("Driving down the street 🚗")

class Plane(Vehicle):
    """A Plane vehicle."""
    def move(self):
        print("Flying high in the sky ✈️")

class Boat(Vehicle):
    """A Boat vehicle."""
    def move(self):
        print("Cruising on the water 🚤")


# Create instances of your classes with unique values
if __name__ == "__main__":
    print("--- Assignment 1: Class Design ---")
    
    # Create instances of the classes
    my_hero = Superhero("The Guardian", "Alex", 80)
    flying_hero = FlyingSuperhero("Skybolt", "Elara", 95, 800)
    strength_hero = SuperStrengthHero("Titan", "Mark", 100, 50)
    
    print("\n")
    
    # Call the methods to see the results
    my_hero.display_info()
    my_hero.special_ability() # Call the generic method
    
    print("\n")
    
    flying_hero.display_info()
    flying_hero.special_ability() # Call the overridden method
    
    print("\n")
    
    strength_hero.display_info()
    strength_hero.special_ability() # Call the overridden method

    print("\n--- Assignment 2: Polymorphism Challenge ---")

    # Create a list of different vehicle objects
    vehicles = [Car(), Plane(), Boat()]
    
    # Iterate through the list and call the same 'move' method on each object
    # The output will be different for each object due to polymorphism
    for vehicle in vehicles:
        vehicle.move()


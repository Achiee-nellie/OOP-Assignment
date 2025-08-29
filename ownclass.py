# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def call(self, number):
        return f"{self.brand} {self.model} is calling {number}..."

    def charge(self):
        return f"{self.brand} {self.model} is charging."

    def __str__(self):
        return f"{self.brand} {self.model} - {self.storage}GB, Battery: {self.battery}mAh"


# Child class with inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # Call parent constructor
        self.cooling_system = cooling_system

    def play_game(self, game):
        return f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling."

    # Polymorphism example: overriding method
    def charge(self):
        return f"{self.brand} {self.model} charges ultra-fast with special gaming charger!"

phone1 = Smartphone("Samsung", "S23", 256, 5000)
phone2 = GamingPhone("Asus", "ROG 7", 512, 6000, "Liquid Cooling")

print(phone1)  
print(phone1.call("123456789"))  
print(phone2)  
print(phone2.play_game("PUBG"))  
print(phone2.charge())  

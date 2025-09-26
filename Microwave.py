class Microwave:
    def __init__(self, brand: str, power_rating: str) -> None:
        self.brand = brand
        self.power_rating = power_rating
        self.turned_on: bool = False

    def turn_on(self) -> None:
        if self.turned_on:
            print(f"{self.brand} microwave is already on.")
        else:
            self.turned_on = True
            print(f"{self.brand} microwave is now on.")

    def turn_off(self) -> None:
        if not self.turned_on:
            print(f"{self.brand} is already off")
        else:
            self.turned_on - False
            print((f"{self.brand} is now turned off"))
    def run(self, seconds: int):
        if self.turned_on:
            print(f"Running {self.brand} for {seconds} seconds")
        else:
            print(f"Microwave is not turned on, please turn on the microwave")

    def __add__(self,other):
        return f'{self.brand} + {other.brand}'
    
    def __str__(self) -> str:
        return f'{self.brand} and {self.power_rating}'
    def __repr__(self) -> str:
        return f'"{self.brand}"  "{self.power_rating}"'
smeg: Microwave = Microwave(brand = "smeg", power_rating = "B") # Istance of Microwave called "smeg". ": Microwave" is a type annotation


"""
smeg.turn_on()
smeg.turn_on()
smeg.run(30)
smeg.turn_off()
"""

bosch:  Microwave = Microwave(brand = "bosch", power_rating = "C")

"""print(repr(smeg))"""
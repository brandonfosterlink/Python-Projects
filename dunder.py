class Dunder:
    def __init__(self, name: str, value1: int, value2: int):
        self.name = name
        self.value1 = value1
        self.value2 = value2

    def __repr__(self):
        return f"Name {self.name}"
    
    def __add__(self, value1, value2):
        return(value1 + value2)
    
    def __sub__(self, value1, value2):
        return f"Subtract = "
    
    def __mul__(self, value1, value2):
        return value1 * value2
    def __str__(self):
        return f"Count 1={self.value1}"
    
d=Dunder("First", 2,2)
print({d.__repr__})
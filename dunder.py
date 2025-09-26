class Dunder:
    def __init__(self, name: str, value: int):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Dunder = {self.name}, Value1 = {self.value}"
    
    def __add__(self, other):
        if isinstance(other, Dunder):
            return self.value + other.value
        return self.value + other
    
    def __sub__(self, other):
        if isinstance(other, Dunder):
            return self.value + other.value
        return self.value - other
    
    def __mul__(self, other):
        if isinstance(other, Dunder):
            return self.value * other.value
        elif isinstance (other, (int, float)):
            return self.value * other
        return NotImplemented
    
    def __str__(self):
        return f"This default print statment gives name {self.name} and value {self.value}"
    
d1=Dunder("First", 2)
d2=Dunder("Second", 3) #d2 for testing Dunder class operation
# d2 = 5 for testing integer operation
print(d1) #__str__
print(d1.__repr__) #__repr__
print(d1 + d2) #__add__
print(d1 - d2) #__sub__
print(d1 * d2) #__mul__
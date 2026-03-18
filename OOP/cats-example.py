class Cat:
    species = 'mammal'

    def __init__(self, name, age):
        self.name = name
        self.age = age


catTom = Cat("Tom", 1)
catJerry = Cat("Jerry", 2)
catKitty = Cat("Kitty", 3)

print(catTom.species)
print(catJerry.age)


def oldest_cat():
    return max(catTom.age, catJerry.age, catKitty.age)


print(f"The oldest cat is {oldest_cat()} years old.")

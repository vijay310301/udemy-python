"""Module representing a class"""


class PlayerCharacter:
    """Class representing a Player"""
    membership = True

    def __init__(self, name="Vijay", age=0):
        if (age > 18):
            self.name = name
            self.age = age

    def run(self):
        print(f"my name is {self.name}")

    @classmethod
    def adding_things(cls, num1, num2):
        return num1 + num2

    @staticmethod
    def adding_things2(num1, num2):
        return num1 + num2


# player1 = PlayerCharacter("Tom", 12)
print(PlayerCharacter.adding_things2(2, 3))

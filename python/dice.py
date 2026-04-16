from random import randint

class Dice:
    def dice1(self):
        return randint(1, 6)

    def dice2(self):
        return randint(1, 6)

    def toss(self):
        return self.dice1() + self.dice2()

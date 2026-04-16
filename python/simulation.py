from bins import Bins
from dice import Dice

class Simulation:
    def __init__(self, number_of_dice, number_of_tosses):
        self.number_of_dice = number_of_dice
        self.number_of_tosses = number_of_tosses
        self.bins = Bins(2, 12)

    def run_simulation(self):
        for _ in range(self.number_of_tosses):
            dice = Dice()
            result = dice.toss()
            self.bins.increment_bin(result)

    def print_results(self):
        for i in range(2, 13):
            print(f"Number of {i}s: {self.bins.get_bin(i)}")

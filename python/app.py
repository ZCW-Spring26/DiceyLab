
import random


def append_to_log(result):
    """Append the result to a log file for record-keeping."""
    with open('roll_log.txt', 'a') as log_file:
        log_file.write(f"{result}\n")


class Bins:
    def __init__(self, min_val, max_val):
        self.bins = [0] * (max_val - min_val + 1)
        self.min_val = min_val

    def increment_bin(self, value):
        if self.min_val <= value < self.min_val + len(self.bins):
            self.bins[value - self.min_val] += 1

    def get_bin(self, value):
        if self.min_val <= value < self.min_val + len(self.bins):
            return self.bins[value - self.min_val]
        return 0


class Dice:
    def roll(self):
        return random.randint(1, 6)


class Simulation:
    def __init__(self, number_of_dice, number_of_tosses):
self.min_sum = number_of_dice

        self.number_of_dice = number_of_dice
        self.number_of_tosses = number_of_tosses
        self.bins = Bins(number_of_dice, number_of_dice * 6)

    def toss(self):
        rolls = []

        for _ in range(self.number_of_dice):
            die = Dice()
            rolls.append(die.roll())

        result = sum(rolls)
        self.bins.increment_bin(result)
        return rolls, result

    def run_simulation(self):
        for _ in range(self.number_of_tosses):
            self.toss()

    def print_results(self):
        """Print the simulation results."""
        print('***')
        print()
        for sum_value in range(self.min_sum, self.max_sum + 1):
        count = self.results.get_bin(sum_value)
        percentage = count / self.number_of_tosses
# Create histogram bar: asterisks = floor(percentage * 100)
        histogram_bars = int((count / self.number_of_tosses) * 100)

        print(f"{sum_value:2d} : {count:8d}: {percentage:.2f} {'*' * histogram_bars}")
        print(f'Simulation of {self.number_of_dice} dice tossed for {self.number_of_tosses} times.')
        print('***')

def main():
        sim = Simulation(2, 10000)
        sim.run_simulation()
        sim.print_results()

        open('roll_log.txt', 'a').close()

        while True:
            print('\nWelcome to Nickys Dice Game!')
            print('Toss')
            print('Check Roll Log')
            print('Exit')
            choice = input('Choose an option to start your game: ').strip().lower()

            if choice == 'toss':
                print('Tossing the dice...')
                rolls, result = sim.toss()
                print('You rolled: ' + ', '.join(str(roll) for roll in rolls))
                append_to_log(result)
                print(f'You rolled a total of: {result}')

            elif choice == 'check roll log':
                try:
                    with open('roll_log.txt', 'r') as log_file:
                        print('Roll Log:')
                        for line in log_file:
                            print(line.strip())
                except FileNotFoundError:
                    print('No roll log found yet.')

            elif choice == 'exit':
                print('Thank you for using Nickys Dice Game. Goodbye!')
                break

            else:
                print('Please choose a valid option.')


if __name__ == '__main__':
    main()
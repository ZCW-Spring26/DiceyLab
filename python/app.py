from simulation import Simulation


def main():
    sim = Simulation(2, 10000)
    sim.run_simulation()
    sim.print_results()

# make interactive menu using similar code to Microbank

if __name__ == "__main__":
    main()

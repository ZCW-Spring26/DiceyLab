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

import random

class NeuralNetwork:
    def __init__(self, r1, r2, r3):
        self.input = r1 + r2 + r3
        self.hidden1  = [random.random() for _ in range(32)]
        self.hidden2 = [random.random() for _ in range(10)]
        self.output = 0

        self.weight1 = [random.random() for _ in range(len(self.input) * len(self.hidden1))]
        self.weight2 = [random.random() for _ in range(len(self.hidden1) * len(self.hidden2))]
        self.weightOut = [random.random() for _ in range(len(self.hidden2))]

    def train(self):
        pass

    
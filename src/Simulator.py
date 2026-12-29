import numpy as np
from RNN import RNN

class Simulator:

    def __init__(self):
        # here we initialize: variables (see FHN script)
        # If needed: input size, and adjacency matrix M can be taken from RNN (input size can be derived from adjacency matrix)
        pass

    def simulate(self, M):
        # Given the adjacency matrix, simulate the network with FHN dynamics
        # we use Forward Euler method. M is adjacency matrix
        # the simulated neuron activity is sent back to main.py, for visualization and also to calculate loss
        pass
from RNN import RNN
from Simulator import Simulator
from Display import visualize
from tqdm import tqdm

def initialize():
    # initialize adjacency matrix A randomly, instantiate RNN
    pass

def create_ground_truth():
    # translate Fishman et al. figures 7,8,9 into three distinct ground truth functions
    pass

def loss(simulation, ground_truth):
    # loss is simply a normalized diff function; how many chromatophores are "wrong" over time when compared to ground truth
    pass

# Main training loop
def main():
    # initialize RNN
    # create ground truths
    # training loop (curriculum learning):
        # for each of the phases of the curriculum (Type I, II and III patterns)
            # simulate current RNN; adjacency matrix is M = RNN.A
            # visualize simulation (save as gif for later inspection) -> also this should produce what we can compare with ground truth
            # calculate loss
            # send loss to RNN and adjust A
            # repeat until loss is less or equal to 1 chromatophore being wrong at any step in the simulation (one per step acceptable)
    pass

if __name__ == "__main__":
    main()
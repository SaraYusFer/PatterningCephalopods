import numpy as np
import matplotlib.pyplot as plt
from tqdm import tqdm

# Same toy network as recurrentmodel.py (2 input neurons, 3 output neurons, chain of
# recurrent connections), but every neuron now follows FitzHugh-Nagumo (FHN) dynamics
# instead of rate dynamics:
#   dv_i/dt = (v_i - v_i^3/3 - w_i + R*I_i) / tau_v
#   dw_i/dt = (v_i + a - b*w_i) / tau_w
#   I_i     = sum_j W_ij * s(v_j) + I_ext_i
#   s(v)    = 1 / (1 + exp(-(v - phi)/k))

# Parameters
tau_v = 1     # (ms) fast time constant: membrane potential (firing)
tau_w = 12.5  # (ms) slow time constant: recovery variable (refractoriness)
a = 0.7       # resting state behaviour (a=0.7, b=0.8 -> excitable: one stable rest state)
b = 0.8       # influence of the recovery variable
R = 1         # scaling of the input current ("resistance")
phi = 0       # sigmoid midpoint: voltage where s(v) = 0.5, i.e. the unit counts as firing
k_s = 0.1     # sigmoid steepness (smaller = sharper; k_s -> 0 gives a step function)

# Variables
input_size = 2  # number of neurons on the input layer
output_size = 3 # number of neurons on the output layer
N = input_size + output_size # all neurons are now FHN units: indices 0-1 input, 2-4 output

# Weights, as in recurrentmodel.py
# Rows represent receiving (postsynaptic) neurons and columns represent sending (presynaptic) neurons
# W_ij > 0 means excitatory and W_ij < 0 inhibitory
W_in = np.array([[1,0],[0,1],[0,0]])      # input -> output (W in recurrentmodel.py)
M = np.array([[0,0,0],[1,0,0],[0,1,0]])   # output -> output: each neuron excites its next neighbor

# Combine both into one N x N weight matrix (the matrix we will learn later)
#               from input   from output
#   to input  [    0      ,      0     ]
#   to output [   W_in    ,      M     ]
W = np.zeros((N, N))
W[input_size:, :input_size] = W_in
W[input_size:, input_size:] = M

# Time
dt = 0.05 # step size (ms); must be much smaller than tau_v for forward Euler to be stable
tmax = 500 # total time (ms)
t = np.arange(0, tmax, dt)
v_hist = np.zeros((len(t), N)) # membrane potential over time for each neuron
I_hist = np.zeros((len(t), N)) # external current over time for each neuron

# Initialization: start every neuron at the FHN resting state (v ~ -1.2, w ~ -0.62)
roots = np.roots([-1/3, 0, 1 - 1/b, -a/b]) # rest point solves v - v^3/3 - (v+a)/b = 0
v_rest = roots[np.abs(roots.imag) < 1e-9].real[0] # keep the single real root
v = np.full(N, v_rest)
w = (v + a) / b
I_ext = np.zeros(N)
v_hist[0] = v

def sigmoid(v):
    return 1 / (1 + np.exp(-(v - phi) / k_s))

# Time loop: forward Euler method
for n in tqdm(range(len(t) - 1)):
    # External current, same schedule as recurrentmodel.py, applied to the input neurons
    I_ext[:] = 0
    if t[n] < 50:
        I_ext[0] = 0.5 # first input neuron from 0 ms
        if t[n] >= 20:
            I_ext[1] = 0.5 # second input neuron from 20 ms
    # after 50 ms we stop applying external current
    # Synaptic current: weighted output of the other neurons plus external current
    I = W @ sigmoid(v) + I_ext
    # FHN dynamics
    dv_dt = (v - v**3 / 3 - w + R * I) / tau_v
    dw_dt = (v + a - b * w) / tau_w
    # Euler update
    v = v + dt * dv_dt
    w = w + dt * dw_dt
    # Store
    v_hist[n+1] = v
    I_hist[n+1] = I_ext

# Visualization
labels = [f"Input {i}" for i in range(input_size)] + [f"Neuron {i}" for i in range(output_size)]
fig, axes = plt.subplots(N, 1, sharex=True, figsize=(8, 8))
for i in range(N):
    axes[i].plot(t, v_hist[:, i], label="v (membrane potential)")
    axes[i].plot(t, I_hist[:, i], "--", label="external current")
    axes[i].set_ylabel(labels[i])
axes[0].legend(loc="upper right")
axes[0].set_title("FHN network: membrane potentials")
axes[-1].set_xlabel("Time (ms)")
plt.tight_layout()
plt.savefig('../../results/FHNsimulation2.png', format='png')
plt.show()


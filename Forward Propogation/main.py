import numpy as np

# 1. Inputs (Maante hain ye 3 features hain)
inputs = np.array([2.0, 3.0, 1.5])

# 2. Weights (Har input ki importance)
weights = np.array([0.8, 0.2, -0.5])

# 3. Bias (Ek extra constant factor)
bias = 2.0

# Forward Propagation Step: (Input * Weight) + Bias
print("--- Forward Propagation Process ---")
weighted_sum = np.dot(inputs, weights) + bias

print(f"Inputs: {inputs}")
print(f"Weights: {weights}")
print(f"Bias: {bias}")
print(f"Result (Weighted Sum): {weighted_sum}")

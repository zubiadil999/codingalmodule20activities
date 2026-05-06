import matplotlib.pyplot as plt


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def relu(x):
    return np.maximum(0, x)


def tanh(x):
    return np.tanh(x)


# Testing our weighted sum from Activity 1
x_val = weighted_sum  # result was 3.45

print(f"\n--- Activation Function Results for {x_val} ---")
print(f"Sigmoid: {sigmoid(x_val):.4f} (Output between 0 and 1)")
print(f"ReLU: {relu(x_val):.4f} (If positive, stays same. If negative, becomes 0)")
print(f"Tanh: {tanh(x_val):.4f} (Output between -1 and 1)")

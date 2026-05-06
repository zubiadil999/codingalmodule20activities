from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Creating a skeleton of a Neural Network
model = Sequential()

# Adding Layers
model.add(Dense(8, input_shape=(3,), activation="relu"))  # Hidden Layer 1 (8 Neurons)
model.add(Dense(4, activation="relu"))  # Hidden Layer 2 (4 Neurons)
model.add(Dense(1, activation="sigmoid"))  # Output Layer (1 Neuron)

# Displaying the architecture
print("Neural Network Layers Summary:")
model.summary()

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Data: [Temperature, Humidity]
# Output: 1 (Yes, play), 0 (No, stay inside)
X = np.array([[30, 80], [20, 20], [10, 50], [35, 10]])
y = np.array([0, 1, 0, 1])

# Build the model
model = Sequential(
    [
        Dense(4, input_dim=2, activation="relu"),  # Input + Hidden Layer
        Dense(1, activation="sigmoid"),  # Output Layer
    ]
)

# Compile
model.compile(loss="binary_crossentropy", optimizer="adam")

print("Model created successfully!")
print(f"This model has {len(model.layers)} layers and is ready to learn.")

# Predicting for a new day: [Temperature: 25, Humidity: 30]
prediction = model.predict(np.array([[25, 30]]))
print(f"\nProbability of playing: {prediction[0][0]:.2f}")

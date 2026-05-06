import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# 1. Dataset: [Size in sq ft, Number of Bedrooms]
# Dummy data for teaching
X = np.array(
    [[600, 1], [800, 2], [1200, 2], [1500, 3], [2000, 3], [2500, 4]], dtype=float
)
# Prices in Lakhs (e.g., 30 Lakhs, 40 Lakhs...)
y = np.array([30, 40, 65, 80, 100, 130], dtype=float)

# Scaling the data (Pro-Tip: Neural Networks numbers ke sath tab ache se khelte hain jab wo chote hon)
X_scaled = X / 1000  # Normalizing size
y_scaled = y / 100  # Normalizing price

# 2. Build the Model
model = Sequential(
    [
        # Input layer with 2 features, 1st Hidden layer with 8 neurons
        Dense(8, input_dim=2, activation="relu"),
        # 2nd Hidden layer
        Dense(4, activation="relu"),
        # Output layer (1 neuron for Price)
        Dense(1),
    ]
)

# 3. Compile the Model
# Optimizer 'adam' is the standard, 'mse' is for predicting numbers
model.compile(optimizer="adam", loss="mean_squared_error")

# 4. Train the Model
print("Training started... Please wait.")
model.fit(X_scaled, y_scaled, epochs=500, verbose=0)  # Epochs = iterations
print("Training Completed!\n")

# 5. Prediction
# Let's predict price for a house: 1800 sq ft and 3 bedrooms
test_house = np.array([[1800, 3]]) / 1000
prediction = model.predict(test_house)

# Scaling back to original Lakhs
final_price = prediction[0][0] * 100
print(f"Predicted Price for 1800 sq ft, 3 BHK: ₹{final_price:.2f} Lakhs")

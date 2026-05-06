# --- PART 2: TRAINING THE ANN ---

print("Starting Training... This might take a few seconds.")

# Training the ANN on the Training set
# batch_size: Har 32 rows ke baad weights update honge
# epochs: Model poora data 100 baar dekhega
history = ann.fit(X_train, y_train, batch_size=32, epochs=100, verbose=1)

print("\nModel Training Completed!")

# --- PART 3: MAKING PREDICTIONS AND EVALUATING ---

# Predicting the Test set results
y_pred = ann.predict(X_test)
y_pred = y_pred > 0.5  # Converting probability (0.7) to True/False (1/0)

# Making the Confusion Matrix
from sklearn.metrics import confusion_matrix, accuracy_score
import seaborn as sns
import matplotlib.pyplot as plt

cm = confusion_matrix(y_test, y_pred)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy Score: {accuracy * 100:.2f}%")

# Visualizing the Confusion Matrix
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Churn Prediction")
plt.show()

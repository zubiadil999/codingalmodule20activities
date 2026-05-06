import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# 1. Load Dataset (Assuming Churn_Modelling.csv)
# link: https://raw.githubusercontent.com/sharmaroshan/Churn-Modelling-Library/master/Churn_Modelling.csv
dataset = pd.read_csv("Churn_Modelling.csv")

# Step 1: Feature Selection
# RowNumber, CustomerId, Surname are useless for prediction (Columns 0,1,2)
X = dataset.iloc[:, 3:13].values  # CreditScore to EstimatedSalary
y = dataset.iloc[:, 13].values  # Exited (Target)

# Step 2: Encoding Categorical Data (Geography & Gender)
# Gender: Label Encoding (Male/Female -> 0/1)
le = LabelEncoder()
X[:, 2] = le.fit_transform(X[:, 2])

# Geography: OneHot Encoding (France, Spain, Germany -> 0,0,1 etc.)
# We use ColumnTransformer for this in modern sklearn
from sklearn.compose import ColumnTransformer

ct = ColumnTransformer(
    transformers=[("encoder", OneHotEncoder(), [1])], remainder="passthrough"
)
X = np.array(ct.fit_transform(X))

# Step 3: Splitting Dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

# Step 4: Feature Scaling (VERY IMPORTANT for ANN)
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

print("Data Preprocessing Done!")
print(f"Input Shape: {X_train.shape[1]} features")

# --- PART 1: BUILDING THE ANN ---

# Initialize the ANN
ann = Sequential()

# Adding the input layer and the first hidden layer
ann.add(Dense(units=6, activation="relu", input_dim=X_train.shape[1]))

# Adding the second hidden layer
ann.add(Dense(units=6, activation="relu"))

# Adding the output layer (Sigmoid because it's a binary classification 0 or 1)
ann.add(Dense(units=1, activation="sigmoid"))

# Compile the ANN
ann.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

print("\nANN Architecture Summary:")
ann.summary()

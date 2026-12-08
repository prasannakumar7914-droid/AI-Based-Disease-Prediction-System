import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import BernoulliNB
from sklearn.metrics import accuracy_score, classification_report

print("===================================")
print(" AI-Based Disease Prediction System")
print("===================================")

# Load dataset
data = pd.read_csv("dataset.csv")

print("\nDataset loaded successfully!")
print("Total records:", len(data))
print("Diseases:")
print(data["disease"].value_counts())

# Separate features and target
X = data.drop("disease", axis=1)
y = data["disease"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Create Bernoulli Naive Bayes model
model = BernoulliNB()

# Train model
model.fit(X_train, y_train)

# Test model
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\n===================================")
print(" Model Information")
print("===================================")
print("Algorithm: Bernoulli Naive Bayes")
print(f"Test Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Save model
with open("disease_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("===================================")
print("Model trained successfully!")
print("Model saved as disease_model.pkl")
print("===================================")
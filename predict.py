import pickle
import pandas as pd

# ==========================================
# Load Trained Model
# ==========================================

with open("disease_model.pkl", "rb") as file:
    model = pickle.load(file)


# ==========================================
# Symptoms Used by the Model
# ==========================================

symptoms = [
    "fever",
    "cough",
    "headache",
    "fatigue",
    "nausea",
    "vomiting",
    "diarrhea",
    "sore_throat",
    "body_pain"
]


# ==========================================
# Display Header
# ==========================================

print("===================================")
print(" AI-Based Disease Prediction System")
print("===================================")


# ==========================================
# Display Available Symptoms
# ==========================================

print("\nAvailable symptoms:")

for symptom in symptoms:
    print("-", symptom.replace("_", " ").title())


print("\nEnter symptoms separated by commas.")
print("Example:")
print("fever, cough, fatigue")


# ==========================================
# Get User Input
# ==========================================

user_input = input("\nEnter symptoms: ").strip()


# Check empty input
if not user_input:
    print("\nPlease enter at least one symptom.")
    exit()


# ==========================================
# Convert User Input
# ==========================================

user_symptoms = []

for symptom in user_input.split(","):

    symptom = symptom.strip().lower()

    # Allow spaces instead of underscores
    symptom = symptom.replace(" ", "_")

    if symptom and symptom not in user_symptoms:
        user_symptoms.append(symptom)


# ==========================================
# Check Invalid Symptoms
# ==========================================

invalid_symptoms = [
    symptom for symptom in user_symptoms
    if symptom not in symptoms
]

if invalid_symptoms:

    print("\n===================================")
    print(" Invalid Symptom(s)")
    print("===================================")

    for symptom in invalid_symptoms:
        print("-", symptom.replace("_", " ").title())

    print("\nPlease use only the symptoms listed above.")

    exit()


# ==========================================
# Create Model Input
# ==========================================

input_data = {}

for symptom in symptoms:
    input_data[symptom] = 0


# Mark entered symptoms as present
for symptom in user_symptoms:
    input_data[symptom] = 1


# Convert to DataFrame
input_df = pd.DataFrame([input_data])


# ==========================================
# Make Prediction
# ==========================================

prediction = model.predict(input_df)[0]

probabilities = model.predict_proba(input_df)[0]

classes = model.classes_


# ==========================================
# Sort Probabilities
# ==========================================

probability_data = list(zip(classes, probabilities))

probability_data.sort(
    key=lambda x: x[1],
    reverse=True
)


top_disease = probability_data[0][0]
top_probability = probability_data[0][1]

second_probability = probability_data[1][1]


# Convert to percentage
confidence = top_probability * 100


# Difference between top two diseases
probability_difference = (
    top_probability - second_probability
) * 100


# ==========================================
# Uncertainty Rules
# ==========================================

# Rule 1:
# Very low confidence

low_confidence = confidence < 60


# Rule 2:
# Top two diseases are too close

close_predictions = probability_difference < 20


# Rule 3:
# Only one symptom was entered

too_few_symptoms = len(user_symptoms) < 2


# Final decision

if low_confidence or close_predictions or too_few_symptoms:

    final_prediction = "Insufficient Information"

else:

    final_prediction = prediction


# ==========================================
# Display Prediction
# ==========================================

print("\n===================================")
print(" Prediction Result")
print("===================================")

print("Symptoms Entered:")

for symptom in user_symptoms:
    print("-", symptom.replace("_", " ").title())


print("\nPredicted Disease:", final_prediction)


# ==========================================
# Display Confidence
# ==========================================

if final_prediction == "Insufficient Information":

    print("\nModel Confidence: Not sufficient")

    print("\nReason:")

    if too_few_symptoms:
        print("- Please enter at least two symptoms.")

    if low_confidence:
        print("- The model confidence is below 60%.")

    if close_predictions:
        print("- The top disease predictions are too close.")

    print("\nPlease enter additional symptoms.")


else:

    print(f"Model Confidence: {confidence:.2f}%")


# ==========================================
# Display All Probabilities
# ==========================================

print("\nModel Probabilities:")

for disease, probability in probability_data:

    print(
        f"- {disease}: "
        f"{probability * 100:.2f}%"
    )


# ==========================================
# Footer
# ==========================================

print("===================================")

print("\nNote:")
print("This system is developed for educational")
print("purposes only and is not a substitute")
print("for professional medical advice.")

print("===================================")
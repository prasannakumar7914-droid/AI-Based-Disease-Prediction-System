from flask import Flask, render_template, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

# ==========================================
# Load trained ML model
# ==========================================

with open("disease_model.pkl", "rb") as file:
    model = pickle.load(file)


# ==========================================
# Symptoms used by the model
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
# Home Page
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# Prediction API
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    user_symptoms = data.get("symptoms", [])


    # --------------------------------------
    # Check minimum symptoms
    # --------------------------------------

    if not user_symptoms:

        return jsonify({
            "success": False,
            "message": "Please select at least two symptoms."
        })


    if len(user_symptoms) < 2:

        return jsonify({
            "success": False,
            "message": "Please select at least two symptoms."
        })


    # --------------------------------------
    # Check invalid symptoms
    # --------------------------------------

    invalid_symptoms = [
        symptom
        for symptom in user_symptoms
        if symptom not in symptoms
    ]

    if invalid_symptoms:

        return jsonify({
            "success": False,
            "message": "Invalid symptom selected."
        })


    # --------------------------------------
    # Create model input
    # --------------------------------------

    input_data = {}

    for symptom in symptoms:
        input_data[symptom] = 0


    # Mark selected symptoms as 1

    for symptom in user_symptoms:
        input_data[symptom] = 1


    # Convert to DataFrame

    input_df = pd.DataFrame([input_data])


    # --------------------------------------
    # Make prediction
    # --------------------------------------

    prediction = model.predict(input_df)[0]

    probabilities = model.predict_proba(input_df)[0]

    classes = model.classes_


    # --------------------------------------
    # Sort probabilities
    # --------------------------------------

    probability_data = list(
        zip(classes, probabilities)
    )

    probability_data.sort(
        key=lambda x: x[1],
        reverse=True
    )


    # Get top two probabilities

    top_disease = probability_data[0][0]

    top_probability = probability_data[0][1]

    second_probability = probability_data[1][1]


    # Convert to percentage

    confidence = top_probability * 100


    # Difference between top two diseases

    probability_difference = (
        top_probability - second_probability
    ) * 100


    # --------------------------------------
    # Uncertainty handling
    # --------------------------------------

    low_confidence = confidence < 60

    close_predictions = probability_difference < 20


    if low_confidence or close_predictions:

        final_prediction = "Insufficient Information"

    else:

        final_prediction = prediction


    # --------------------------------------
    # Prepare probability data
    # --------------------------------------

    probability_result = []


    for disease, probability in probability_data:

        probability_result.append({

            "disease": disease,

            "probability": round(
                probability * 100,
                2
            )

        })


    # --------------------------------------
    # Send result to website
    # --------------------------------------

    return jsonify({

        "success": True,

        "prediction": final_prediction,

        "confidence": round(
            confidence,
            2
        ),

        "probabilities": probability_result,

        "selected_symptoms": user_symptoms

    })


# ==========================================
# Run Flask Application
# ==========================================

if __name__ == "__main__":

    print("===================================")
    print(" AI-Based Disease Prediction System")
    print("===================================")

    print("Starting Flask web server...")

    print("Open http://127.0.0.1:5000")

    print("===================================")


    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )

# AI-Based Disease Prediction System

An educational Machine Learning project that predicts possible diseases based on user-selected symptoms using Python and Scikit-learn.

## About the Project

The AI-Based Disease Prediction System demonstrates how Machine Learning can analyze symptoms and predict possible diseases.

Users can select symptoms, and the trained Machine Learning model provides a predicted disease along with probability estimates.

The project includes a web-based interface built using Flask, HTML, CSS, and JavaScript.

## Objectives

- Develop a basic Machine Learning model for disease prediction.
- Analyze symptoms using a structured dataset.
- Predict possible diseases based on selected symptoms.
- Display prediction results and probability estimates.
- Build a simple and user-friendly web application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset handling and processing |
| Scikit-learn | Machine Learning |
| Bernoulli Naive Bayes | Prediction algorithm |
| Flask | Backend web framework |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| CSV | Dataset storage |

## Machine Learning Algorithm

This project uses the **Bernoulli Naive Bayes** classification algorithm.

The model is trained using symptom data and their corresponding disease labels.

### Dataset Details

- Total records: 80
- Disease categories: 4
- Records per category: 20
- Input features: 9 binary symptom features

### Disease Categories

1. Common Cold
2. Dengue
3. Flu
4. Food Poisoning

### Symptoms Used

- Fever
- Cough
- Headache
- Fatigue
- Nausea
- Vomiting
- Diarrhea
- Sore Throat
- Body Pain

## Key Features

- Symptom-based disease prediction.
- Machine Learning classification.
- Probability estimates for predicted diseases.
- Web-based user interface.
- Symptom selection using checkboxes.
- Input validation.
- Uncertainty handling for low-confidence predictions.
- Clear and reset functionality.
- Educational medical disclaimer.

## Project Structure

```text
AI_Disease_Prediction/
│
├── dataset.csv
├── train_model.py
├── predict.py
├── app.py
├── disease_model.pkl
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/prasannakumar7914-droid/AI-Based-Disease-Prediction-System.git
```

### 2. Open the Project Folder

```bash
cd AI-Based-Disease-Prediction-System
```

### 3. Install Required Libraries

```bash
pip install pandas scikit-learn flask
```

### 4. Train the Machine Learning Model

```bash
python train_model.py
```

### 5. Run the Web Application

```bash
python app.py
```

### 6. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## Model Performance

The model achieved **100% accuracy** on the project's 16-record test split.

This result is specific to the small educational dataset and does not represent real-world medical accuracy or clinical validation.

## Expected Results

- Accepts selected symptoms as input.
- Processes symptoms using the trained model.
- Predicts a possible disease category.
- Displays probability estimates.
- Provides an insufficient-information response when prediction confidence is low.

## Training, Internship & Professional Development

### Artificial Intelligence Training – TOP GRADE

- Successfully completed training in **Master The Art Of Artificial Intelligence**.
- Training period: 10 August 2026 – 14 October 2026.
- Certificate issued in the name of Eda Prasanna Kumar.

### Artificial Intelligence Internship – TOP GRADE

- Completed an internship in **Master The Art Of Artificial Intelligence**.
- Internship period stated on the completion certificate: 10 August 2026 – 14 October 2026.
- Demonstrated active participation, consistency, determination and innovation throughout the internship.

### Internship Domain

- Organization: TOPGRADE INNOVATION.
- Domain: Artificial Intelligence – Industrial Applications.
- Internship offer letter issued on: 30 July 2026.

### Internship Academic Credit Recommendation

- TOP GRADE recommended that the respective college/university award **2 to 3 Academic Credit Points**, based on internship performance and dedication.

### Placement Guidance & Career Development

Successfully completed the Placement Guidance & Career Development Program conducted by TOPGRADE INNOVATION.

The program covered:

- Professional communication.
- Interview strategies.
- Aptitude enhancement.
- Workplace preparedness.
- Career readiness and employability skills.

## Future Improvements

- Expand the dataset with larger and more reliable data.
- Include additional disease categories and symptoms.
- Improve model evaluation using larger test datasets.
- Explore additional Machine Learning algorithms.
- Improve the user interface and prediction explanations.

## Disclaimer

**This project is developed for educational purposes only.**

The predictions are not medical diagnoses and should not be used for medical decisions, treatment, or self-medication. Always consult a qualified healthcare professional for medical advice.

## Author

**Prasanna Kumar**

GitHub: [prasannakumar7914-droid](https://github.com/prasannakumar7914-droid)

Project Repository: [AI-Based-Disease-Prediction-System](https://github.com/prasannakumar7914-droid/AI-Based-Disease-Prediction-System)
from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# ===============================
# Load all models & features
# ===============================
models = {
    "Logistic Regression": joblib.load("model_logreg.pkl"),
    "Random Forest": joblib.load("model.pkl"),
    "Decision Tree": joblib.load("model_xgb.pkl")  # check this filename – make sure it's actually your DecisionTree model file
}

feature_names = joblib.load("model_features.pkl")  # same for all models


@app.route('/')
def home():
    return render_template('index.html', model_names=list(models.keys()))


@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get selected model
        selected_model_name = request.form.get("model_choice")
        model = models.get(selected_model_name)

        if model is None:
            raise ValueError(f"Unknown model selected: {selected_model_name}")

        # Collect input data in the correct order
        input_data = [float(request.form.get(feat, 0)) for feat in feature_names]
        input_array = np.array([input_data])

        # Predict class and probability
        prediction = model.predict(input_array)[0]
        prediction_proba = model.predict_proba(input_array)[0]

        # Probability of cancellation (class 1)
        cancel_prob = float(prediction_proba[1])
        honour_prob = float(prediction_proba[0])

        # Build result
        if prediction == 1:
            result = {
                "prediction": 1,
                "label": "⚠️ This booking is likely to be CANCELLED.",
                "probability": round(cancel_prob * 100, 2),
                "model": selected_model_name
            }
        else:
            result = {
                "prediction": 0,
                "label": "✅ This booking is likely to be HONOURED.",
                "probability": round(honour_prob * 100, 2),
                "model": selected_model_name
            }

        return render_template('index.html', result=result, model_names=list(models.keys()))

    except Exception as e:
        print(f"⚠️ Error during prediction: {e}")
        return jsonify({'error': str(e)})


if __name__ == "__main__":
    app.run(debug=True)

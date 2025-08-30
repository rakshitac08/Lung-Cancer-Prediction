import requests

url = "http://127.0.0.1:5001/predict"

# Example input with all required features (use realistic or dummy values)
input_data = {
    "Age": 55,
    "Gender": 1,
    "Air Pollution": 5,
    "Alcohol use": 3,
    "Dust Allergy": 4,
    "OccuPational Hazards": 2,
    "Genetic Risk": 4,
    "chronic Lung Disease": 3,
    "Balanced Diet": 4,
    "Obesity": 3,
    "Smoking": 5,
    "Passive Smoker": 2,
    "Chest Pain": 4,
    "Coughing of Blood": 1,
    "Fatigue": 3,
    "Weight Loss": 2,
    "Shortness of Breath": 4,
    "Wheezing": 3,
    "Swallowing Difficulty": 1,
    "Clubbing of Finger Nails": 1,
    "Frequent Cold": 3,
    "Dry Cough": 4,
    "Snoring": 2
}

response = requests.post(url, json=input_data)

print("Prediction:", response.json())

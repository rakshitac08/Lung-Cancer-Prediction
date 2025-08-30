
# Lung Cancer Severity Prediction (with DevOps & Streamlit UI)

This project predicts the **severity level of lung cancer** using patient health data. It integrates **AI model training*, a **Flask API**, **Docker-based deployment**, and an interactive **Streamlit frontend**.

#Tech Stack

- Python 3.9  
- Scikit-learn  
- Flask  
- Docker  
- Streamlit  
- VS Code  
- Anaconda (local environment)

#Project Structure


LUNG-CANCER-PROJECT/ 
│ 
├── data/ 
│ └── cancer patient data sets.csv # Raw dataset │ 
├── models/ 
│ └── trained_model.pkl # Trained machine learning model │ 
├── notebooks/ │ └── eda_and_modelling.ipynb # Exploratory Data Analysis and model training notebook │ 
├── outputs/ │ └── (Optional output files directory) │ 
├── src/ # Source code for model training and prediction 
│ ├── config.py # Configuration (e.g., label mappings, constants) 
│ ├── data_loader.py # Data loading and preprocessing logic 
│ ├── predict.py # Prediction logic using trained model 
│ └── train_model.py # Script to train the model 
│ ├── app.py # Flask API to serve predictions 
├── Dockerfile # Dockerfile to containerize the API 
├── lung_cancer_model.ipynb # Notebook version of the training logic 
├── predicted_results.csv # Output predictions for test samples 
├── README.md # Project documentation 
├── requirements.txt # Python dependencies 
├── streamlit_app.py # Streamlit UI to interact with the model 
└── test_api.py # Script to test the Flask API endpoint

# How to Run

###  1. Train the Model

```bash
docker build -t lung-cancer-api .
docker run lung-cancer-api
```

##  2. Start the Flask API

```bash
docker run -p 5002:5000 lung-cancer-api
```

## 3. Launch Streamlit UI

```bash
cd ui
streamlit run streamlit_app.py
```

> Make sure Docker container is running before launching the UI.

---

# Model Details

- Model Used: Random Forest Classifier  
- Input Features: 23 clinical features including age, air pollution, smoking, etc.  
- Output: Severity Level → Low, Medium, High  

---

## Project Goal

Build an **AI-powered pipeline** to assist medical professionals in quickly assessing lung cancer severity. The integration of **Streamlit and Docker** ensures ease of use and cross-platform deployment.

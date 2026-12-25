# 🔍 Fake Job Detector

A lightweight, intelligent system that analyzes job descriptions and predicts whether a posting is **legit** or **potentially fraudulent**.  
Built with a focus on **accuracy**, **clarity**, and **real-world usability**.

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/Credit%20%2B%20Permission%20Required-purple.svg)

## 🚀 Features

- **ML-powered text classification** (TF-IDF + classifier)  
- **Clean Streamlit UI** for instant analysis  
- **Real-time predictions** with confidence scores  
- **Explainable insights** (keywords & patterns identified by the model)  
- **Secure design** – datasets and model weights are **not included**  

## 🧠 Tech Stack  
- Python 3.11  
- Scikit-learn  
- Pandas / NumPy  
- Streamlit  
- NLTK / spaCy (optional preprocessing)  
- Joblib (model persistence)

## 📁 Structure
> **Note:**  
> Datasets and trained model weights are intentionally **not** included in this repository for privacy and size constraints.
```
fake-job-detector/
├── data/              # Datasets and training data
├── docs/              # Documentation and guides
├── models/            # Trained ML models
├── notebooks/         # Jupyter notebooks for analysis
├── scripts/           # Utility scripts and tools
├── src/               # Source code
│   ├── api/           # FastAPI REST endpoints
│   ├── features/      # Feature engineering
│   ├── model/         # ML model training and prediction
│   ├── ocr_utils/     # Optical Character Recognition
│   ├── ui/            # Web interface
│   └── tests/         # Test suites
├── deliverables/      # Project outputs and reports
└── infra/            # Infrastructure configurations
```

## 🔧 Installation  

### 1️⃣ Clone the repository
```bash
git clone https://github.com/bevinkatti/fake-job-detector.git
cd fake-job-detector
```
## Install dependencies
```
pip install -r requirements.txt
```
## 🎯 Usage

### Using the Web Interface

python src/ui/app.py  or  
python -m streamlit run src/ui/app.py

Access the application at \http://localhost:8501\

### Using the API
\
python src/api/main.py

API documentation available at \http://localhost:8000/docs\

### Run the App▶️ 
streamlit run app.py
or 
run the run.bat file

### How It Works📝 

Input Input text is cleaned and preprocessed
TF-IDF vectorizer converts text into numerical features
ML classifier predicts:
Legit
Fake
Streamlit UI displays prediction + confidence score
Model highlights suspicious patterns such as:
Unrealistic salaries
Urgent hiring messaging
Poor grammar
No company details
Requests for money or fees
## 📊 Model Performance

- **Accuracy**: 94.2%
- **Precision**: 96.1%
- **Recall**: 92.8%
- **F1-Score**: 94.4%


##  License 📝

This project is licensed under the Apache License - see the [LICENSE](LICENSE) file for details.

###  Mini Project Team🌟

Abhishek Bevinkatti  
Arun Vannur  
Pranit Teradal  
Rohan Rajannavar  

CSE(Artificial Intelligence & Machine Leaarning)
---

**created to Protect Job Seekers Worldwide** 🌍


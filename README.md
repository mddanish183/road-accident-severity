# 🚗 Road Accident Severity Prediction

A Machine Learning-based application that predicts road accident severity using environmental, weather, and time-related conditions.

This project uses a trained Random Forest Classifier to analyze input features and classify accident severity into four levels.

---

## 📌 Project Overview

Road accidents are influenced by several factors, including temperature, humidity, atmospheric pressure, visibility, wind speed, and time.

The objective of this project is to analyze accident-related data and develop a Machine Learning model that predicts accident severity based on these conditions.

The project includes data preprocessing, exploratory data analysis, feature engineering, model training, and an interactive Streamlit application.

---

## ✨ Key Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Handling Imbalanced Data
- Random Forest Classification
- Model Hyperparameter Tuning
- Model Evaluation
- Interactive Streamlit Web Application
- Accident Severity Prediction

---

## 🧠 Machine Learning Workflow

1. **Data Collection:** Working with a large road accident dataset.
2. **Data Preprocessing:** Cleaning data and preparing relevant features.
3. **Exploratory Data Analysis:** Identifying patterns and relationships in accident data.
4. **Feature Engineering:** Preparing input features for model training.
5. **Model Training:** Training a Random Forest Classifier.
6. **Model Optimization:** Applying hyperparameter tuning and class balancing.
7. **Model Evaluation:** Evaluating performance using classification metrics.
8. **Prediction:** Integrating the trained model into a Streamlit application.

---

## ⚙️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualization | Matplotlib, Seaborn |
| Algorithm | Random Forest Classifier |
| Web Application | Streamlit |
| Model Storage | Pickle |
| Development Tools | Jupyter Notebook, VS Code |

---

## 📊 Model Details

**Algorithm:** Random Forest Classifier

Optimization techniques:
- Hyperparameter Tuning
- Class Balancing
- Feature Engineering

**Evaluation Metrics:**
- Accuracy Score
- Classification Report
- Confusion Matrix

---

## 🌐 Application Inputs

The Streamlit application accepts the following inputs:

| Input Feature | Description |
|---|---|
| Hour | Hour of the day (0–23) |
| Temperature(F) | Temperature in Fahrenheit |
| Humidity(%) | Humidity percentage |
| Pressure | Atmospheric pressure |
| Visibility | Visibility distance |
| Wind Speed | Wind speed |

### 🎯 Prediction Categories

The model classifies accident severity into four categories:

- 🟢 Low Severity
- 🟡 Moderate Severity
- 🟠 High Severity
- 🔴 Very High Severity

---

## 📂 Project Structure

```text
road-accident-severity/
│
├── app/
│   └── app.py
│
├── models/
│   ├── accident_model.pkl
│   └── columns.pkl
│
├── notebooks/
│   └── Jupyter Notebooks
│
├── .gitignore
│
└── README.md
```

*Note: The structure above represents the expected application and model files. Adjust filenames or folders if your actual repository differs.*

---

## 📁 Dataset Information

The dataset used in this project is very large and could not be uploaded directly to GitHub because of file-size limitations.

Therefore, the complete original dataset is not included in this repository.

The repository focuses on the source code, notebooks, and project documentation.

To reproduce the model training process, the dataset must be obtained separately.

**Note:** The trained model files are also required to run the Streamlit application.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/mddanish183/road-accident-severity.git
```

### 2. Navigate to the Project Directory

```bash
cd road-accident-severity
```

### 3. Install Dependencies

```bash
pip install streamlit pandas numpy scikit-learn matplotlib seaborn
```

### 4. Prepare Model Files

Make sure the following files are available inside the `models` directory:

```text
models/
├── accident_model.pkl
└── columns.pkl
```

These files are required for loading the trained model and its expected input columns.

### 5. Run the Streamlit Application

```bash
streamlit run app/app.py
```

If your application file has a different name, replace `app.py` with its actual filename.

---

## 🎯 Project Objectives

- Analyze road accident data.
- Understand the relationship between environmental conditions and accident severity.
- Apply Machine Learning techniques to a real-world prediction problem.
- Explore data preprocessing and feature engineering.
- Build an interactive application for accident severity prediction.

---

## 👨‍💻 Author

**Md Danish Ali**

B.Tech Computer Science & Engineering (AI & ML) Student

- GitHub: https://github.com/mddanish183
- LinkedIn: https://www.linkedin.com/in/md-danish-ali-ai-ml/
- Portfolio: https://md-danish-ali-portfolio.vercel.app/

---

⭐ If you find this project interesting, feel free to explore the repository!

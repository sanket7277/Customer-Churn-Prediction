# Customer Churn Prediction System

This is my final year Computer Engineering project. It is a Machine Learning web application built using Python, Flask, and Scikit-Learn that predicts whether a telecom customer is likely to churn (leave the company) based on their demographics, account information, and service usage.

## 🌟 Features
- **User Authentication:** Secure login and registration using Flask-Login and Bcrypt.
- **Interactive Dashboard:** Visualizes total predictions and churn rate with Chart.js.
- **Machine Learning Prediction:** Uses Logistic Regression (or Random Forest) to predict churn probability based on 19 customer features.
- **Prediction History:** Saves all user predictions in a SQLite database with pagination.
- **EDA Dashboard:** Displays data visualization charts directly in the web app.
- **Model Comparison:** Compares Logistic Regression and Random Forest metrics (Accuracy, F1-Score, Confusion Matrix).

## 🛠️ Tech Stack
- **Backend:** Python 3, Flask
- **Machine Learning:** Scikit-Learn, Pandas, NumPy
- **Frontend:** HTML5, CSS3, Bootstrap 5, Chart.js
- **Database:** SQLite with Flask-SQLAlchemy
- **Other Tools:** Jupyter Notebook for EDA, joblib for model saving

## 📂 Project Structure
```text
customer_churn_prediction/
├── app.py                 # Main application file
├── config.py              # Configuration settings
├── models.py              # Database models
├── train_models.py        # Script to train and save ML models
├── requirements.txt       # Project dependencies
├── dataset/               # Folder for CSV dataset
├── models/                # Saved .pkl models
├── notebook/              # Jupyter notebook for EDA
├── routes/                # Flask Blueprints (auth, main, pred, eda)
├── static/                # CSS and JS files
├── templates/             # HTML Jinja2 templates
└── utils/                 # Preprocessing and model loader helpers
```

## ⚙️ Installation & Setup

1. **Clone the repository or extract the zip file**
2. **Create a Virtual Environment (Optional but recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Download the Dataset**
   - Place the `WA_Fn-UseC_-Telco-Customer-Churn.csv` file inside the `dataset/` folder.
   - You can download it from Kaggle (Telco Customer Churn dataset).
5. **Train the Models**
   - Run the training script to generate the `.pkl` files inside the `models/` folder:
   ```bash
   python train_models.py
   ```
6. **Run the Application**
   ```bash
   python app.py
   ```
7. **Access the Web App**
   - Open your browser and go to `http://127.0.0.1:5000`

## 📊 Dataset
The dataset used is the **Telco Customer Churn** dataset. It contains 7,043 rows and 21 columns including customer demographics, services signed up for, and account information.

## 🚀 Future Scope
- Deploy the web application on Heroku, PythonAnywhere, or AWS.
- Add an API endpoint so mobile apps can use the prediction engine.
- Hyperparameter tuning using GridSearchCV to further improve accuracy.
- Support batch predictions by uploading a CSV file.

---
*Developed by **Sanket Kolhe** - Final Year Computer Engineering Project 2025*

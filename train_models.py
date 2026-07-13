"""
Train ML models for Customer Churn Prediction
Run this script once to generate model files before starting the Flask app.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os
import warnings
warnings.filterwarnings('ignore')


def load_and_clean_data():
    print("Loading dataset...")
    df = pd.read_csv('dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv')

    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")

    # drop customerID - not useful for prediction
    df.drop('customerID', axis=1, inplace=True)

    # TotalCharges has some blank values, convert to numeric
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)

    # remove duplicates if any
    before = len(df)
    df.drop_duplicates(inplace=True)
    after = len(df)
    if before != after:
        print(f"Removed {before - after} duplicate rows")

    # convert target to binary
    df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

    print(f"Churn distribution:\n{df['Churn'].value_counts()}")
    return df


def encode_features(df):
    print("\nEncoding features...")

    # SeniorCitizen is already 0/1
    # binary yes/no columns
    binary_cols = ['Partner', 'Dependents', 'PhoneService', 'PaperlessBilling']
    for col in binary_cols:
        df[col] = df[col].map({'Yes': 1, 'No': 0})

    # gender
    df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})

    # one hot encoding for categorical columns
    cat_cols = ['MultipleLines', 'InternetService', 'OnlineSecurity', 'OnlineBackup',
                'DeviceProtection', 'TechSupport', 'StreamingTV', 'StreamingMovies',
                'Contract', 'PaymentMethod']

    df = pd.get_dummies(df, columns=cat_cols, drop_first=True)

    print(f"Features after encoding: {df.shape[1]}")
    return df


def train_models(df):
    print("\nSplitting data...")
    X = df.drop('Churn', axis=1)
    y = df['Churn']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print(f"Train set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")

    # feature scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # ---- Logistic Regression ----
    print("\n" + "="*50)
    print("Training Logistic Regression...")
    print("="*50)

    lr = LogisticRegression(max_iter=1000, random_state=42)
    lr.fit(X_train_scaled, y_train)
    lr_pred = lr.predict(X_test_scaled)

    lr_acc = accuracy_score(y_test, lr_pred)
    print(f"\nAccuracy: {lr_acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, lr_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, lr_pred))

    # ---- Random Forest ----
    print("\n" + "="*50)
    print("Training Random Forest...")
    print("="*50)

    rf = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    rf.fit(X_train_scaled, y_train)
    rf_pred = rf.predict(X_test_scaled)

    rf_acc = accuracy_score(y_test, rf_pred)
    print(f"\nAccuracy: {rf_acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, rf_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, rf_pred))

    # compare
    print("\n" + "="*50)
    print("MODEL COMPARISON")
    print("="*50)
    print(f"Logistic Regression Accuracy: {lr_acc:.4f}")
    print(f"Random Forest Accuracy:       {rf_acc:.4f}")

    if lr_acc >= rf_acc:
        print("\n>> Logistic Regression performs better. Using it as primary model.")
    else:
        print("\n>> Random Forest performs better. Using it as primary model.")

    # save models
    os.makedirs('models', exist_ok=True)
    joblib.dump(lr, 'models/logistic_model.pkl')
    joblib.dump(rf, 'models/random_forest_model.pkl')
    joblib.dump(scaler, 'models/scaler.pkl')
    print("\nModels saved to /models folder.")

    # save feature column names for reference
    feature_names = list(X.columns)
    print(f"\nFeature columns ({len(feature_names)}):")
    for i, f in enumerate(feature_names):
        print(f"  {i+1}. {f}")


if __name__ == '__main__':
    df = load_and_clean_data()
    df = encode_features(df)
    train_models(df)
    print("\nDone! You can now start the Flask app with: python app.py")

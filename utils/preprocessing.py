import numpy as np
import joblib
import os

# feature order must match training exactly
FEATURE_COLUMNS = [
    'SeniorCitizen', 'tenure', 'MonthlyCharges', 'TotalCharges',
    'gender_Male',
    'Partner_Yes', 'Dependents_Yes', 'PhoneService_Yes', 'PaperlessBilling_Yes',
    'MultipleLines_No phone service', 'MultipleLines_Yes',
    'InternetService_Fiber optic', 'InternetService_No',
    'OnlineSecurity_No internet service', 'OnlineSecurity_Yes',
    'OnlineBackup_No internet service', 'OnlineBackup_Yes',
    'DeviceProtection_No internet service', 'DeviceProtection_Yes',
    'TechSupport_No internet service', 'TechSupport_Yes',
    'StreamingTV_No internet service', 'StreamingTV_Yes',
    'StreamingMovies_No internet service', 'StreamingMovies_Yes',
    'Contract_One year', 'Contract_Two year',
    'PaymentMethod_Credit card (automatic)',
    'PaymentMethod_Electronic check',
    'PaymentMethod_Mailed check'
]


def yes_no(val):
    return 1 if val == 'Yes' else 0


def preprocess_input(form):
    """
    Convert raw form data dict into a numpy array
    that matches the training feature order.
    """
    feat = {}

    # numeric / binary
    feat['SeniorCitizen'] = int(form['senior_citizen'])
    feat['tenure'] = float(form['tenure'])
    feat['MonthlyCharges'] = float(form['monthly_charges'])
    feat['TotalCharges'] = float(form['total_charges'])

    feat['gender_Male'] = 1 if form['gender'] == 'Male' else 0
    feat['Partner_Yes'] = yes_no(form['partner'])
    feat['Dependents_Yes'] = yes_no(form['dependents'])
    feat['PhoneService_Yes'] = yes_no(form['phone_service'])
    feat['PaperlessBilling_Yes'] = yes_no(form['paperless_billing'])

    # MultipleLines (base = No)
    ml = form['multiple_lines']
    feat['MultipleLines_No phone service'] = 1 if ml == 'No phone service' else 0
    feat['MultipleLines_Yes'] = 1 if ml == 'Yes' else 0

    # InternetService (base = DSL)
    inet = form['internet_service']
    feat['InternetService_Fiber optic'] = 1 if inet == 'Fiber optic' else 0
    feat['InternetService_No'] = 1 if inet == 'No' else 0

    # internet-dependent services
    def internet_flags(val, prefix):
        feat[prefix + '_No internet service'] = 1 if val == 'No internet service' else 0
        feat[prefix + '_Yes'] = 1 if val == 'Yes' else 0

    internet_flags(form['online_security'], 'OnlineSecurity')
    internet_flags(form['online_backup'], 'OnlineBackup')
    internet_flags(form['device_protection'], 'DeviceProtection')
    internet_flags(form['tech_support'], 'TechSupport')
    internet_flags(form['streaming_tv'], 'StreamingTV')
    internet_flags(form['streaming_movies'], 'StreamingMovies')

    # Contract (base = Month-to-month)
    cont = form['contract']
    feat['Contract_One year'] = 1 if cont == 'One year' else 0
    feat['Contract_Two year'] = 1 if cont == 'Two year' else 0

    # PaymentMethod (base = Bank transfer (automatic))
    pm = form['payment_method']
    feat['PaymentMethod_Credit card (automatic)'] = 1 if pm == 'Credit card (automatic)' else 0
    feat['PaymentMethod_Electronic check'] = 1 if pm == 'Electronic check' else 0
    feat['PaymentMethod_Mailed check'] = 1 if pm == 'Mailed check' else 0

    # build array in correct order
    arr = np.array([[feat[col] for col in FEATURE_COLUMNS]])

    # scale using saved scaler
    scaler_path = os.path.join('models', 'scaler.pkl')
    if os.path.exists(scaler_path):
        scaler = joblib.load(scaler_path)
        arr = scaler.transform(arr)

    return arr

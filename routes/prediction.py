from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import PredictionHistory, db
from utils.preprocessing import preprocess_input
from utils.model_loader import get_model
import os

pred_bp = Blueprint('pred', __name__)


@pred_bp.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    if request.method == 'POST':
        # collect form data
        form_data = {
            'gender': request.form.get('gender'),
            'senior_citizen': request.form.get('senior_citizen'),
            'partner': request.form.get('partner'),
            'dependents': request.form.get('dependents'),
            'tenure': request.form.get('tenure'),
            'phone_service': request.form.get('phone_service'),
            'multiple_lines': request.form.get('multiple_lines'),
            'internet_service': request.form.get('internet_service'),
            'online_security': request.form.get('online_security'),
            'online_backup': request.form.get('online_backup'),
            'device_protection': request.form.get('device_protection'),
            'tech_support': request.form.get('tech_support'),
            'streaming_tv': request.form.get('streaming_tv'),
            'streaming_movies': request.form.get('streaming_movies'),
            'contract': request.form.get('contract'),
            'paperless_billing': request.form.get('paperless_billing'),
            'payment_method': request.form.get('payment_method'),
            'monthly_charges': request.form.get('monthly_charges'),
            'total_charges': request.form.get('total_charges'),
        }

        # basic validation
        try:
            tenure_val = int(form_data['tenure'])
            monthly_val = float(form_data['monthly_charges'])
            total_val = float(form_data['total_charges'])
            if tenure_val < 0 or monthly_val < 0 or total_val < 0:
                raise ValueError
        except (ValueError, TypeError):
            flash('Please enter valid numeric values for tenure and charges.', 'danger')
            return render_template('predict.html', form_data=form_data)

        # check models exist
        model_path = os.path.join('models', 'logistic_model.pkl')
        if not os.path.exists(model_path):
            flash('ML models not found. Please run train_models.py first.', 'warning')
            return render_template('predict.html', form_data=form_data)

        # preprocess and predict
        features = preprocess_input(form_data)
        model = get_model('logistic')
        prediction_val = model.predict(features)[0]
        proba = model.predict_proba(features)[0]

        result_label = 'Churn' if prediction_val == 1 else 'No Churn'
        confidence = round(proba[1] * 100, 2) if prediction_val == 1 else round(proba[0] * 100, 2)

        # save to database
        record = PredictionHistory(
            user_id=current_user.id,
            prediction=result_label,
            probability=confidence,
            gender=form_data['gender'],
            senior_citizen=form_data['senior_citizen'],
            partner=form_data['partner'],
            dependents=form_data['dependents'],
            tenure=int(form_data['tenure']),
            phone_service=form_data['phone_service'],
            multiple_lines=form_data['multiple_lines'],
            internet_service=form_data['internet_service'],
            online_security=form_data['online_security'],
            online_backup=form_data['online_backup'],
            device_protection=form_data['device_protection'],
            tech_support=form_data['tech_support'],
            streaming_tv=form_data['streaming_tv'],
            streaming_movies=form_data['streaming_movies'],
            contract=form_data['contract'],
            paperless_billing=form_data['paperless_billing'],
            payment_method=form_data['payment_method'],
            monthly_charges=float(form_data['monthly_charges']),
            total_charges=float(form_data['total_charges'])
        )
        db.session.add(record)
        db.session.commit()

        explanation = build_explanation(form_data, result_label, confidence)

        return render_template('result.html',
                               result=result_label,
                               confidence=confidence,
                               explanation=explanation,
                               data=form_data)

    return render_template('predict.html', form_data={})


def build_explanation(data, result, confidence):
    """Generate a simple human-readable explanation of the prediction."""
    reasons = []

    if data['contract'] == 'Month-to-month':
        reasons.append('month-to-month contract (higher churn risk)')
    elif data['contract'] == 'Two year':
        reasons.append('two-year contract (lower churn risk)')

    tenure = int(data['tenure'])
    if tenure < 12:
        reasons.append(f'low tenure of {tenure} months')
    elif tenure > 36:
        reasons.append(f'long tenure of {tenure} months (loyal customer)')

    monthly = float(data['monthly_charges'])
    if monthly > 70:
        reasons.append(f'high monthly charges of ${monthly}')
    elif monthly < 30:
        reasons.append(f'low monthly charges of ${monthly}')

    if data['internet_service'] == 'Fiber optic':
        reasons.append('fiber optic internet service (associated with higher churn)')

    if data['tech_support'] == 'No':
        reasons.append('no tech support subscription')

    if data['online_security'] == 'No':
        reasons.append('no online security service')

    if not reasons:
        reasons.append('the overall customer profile')

    reasons_text = ', '.join(reasons)

    if result == 'Churn':
        return f"The model predicts this customer is likely to churn (confidence: {confidence}%). Key factors: {reasons_text}."
    else:
        return f"The model predicts this customer will stay (confidence: {confidence}%). Supporting factors: {reasons_text}."


@pred_bp.route('/history')
@login_required
def history():
    page = request.args.get('page', 1, type=int)
    preds = PredictionHistory.query.filter_by(user_id=current_user.id)\
        .order_by(PredictionHistory.predicted_at.desc())\
        .paginate(page=page, per_page=10)

    return render_template('history.html', preds=preds)

from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from models import PredictionHistory
from sqlalchemy import func
import json

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
@main_bp.route('/dashboard')
@login_required
def dashboard():
    # get all predictions for this user
    all_preds = PredictionHistory.query.filter_by(user_id=current_user.id).all()

    total = len(all_preds)
    churn_count = sum(1 for p in all_preds if p.prediction == 'Churn')
    no_churn_count = total - churn_count

    # recent 5 predictions
    recent = PredictionHistory.query.filter_by(user_id=current_user.id)\
        .order_by(PredictionHistory.predicted_at.desc()).limit(5).all()

    # monthly prediction counts for chart (last 6 months)
    monthly_data = db_monthly_counts(current_user.id)

    return render_template('dashboard.html',
                           total=total,
                           churn_count=churn_count,
                           no_churn_count=no_churn_count,
                           recent=recent,
                           monthly_data=json.dumps(monthly_data))


def db_monthly_counts(user_id):
    from models import db, PredictionHistory
    from datetime import datetime, timedelta

    result = {}
    now = datetime.utcnow()

    for i in range(5, -1, -1):
        month_date = now - timedelta(days=30 * i)
        month_label = month_date.strftime('%b %Y')
        count = PredictionHistory.query.filter(
            PredictionHistory.user_id == user_id,
            func.strftime('%Y-%m', PredictionHistory.predicted_at) == month_date.strftime('%Y-%m')
        ).count()
        result[month_label] = count

    return result


@main_bp.route('/about')
@login_required
def about():
    return render_template('about.html')


@main_bp.route('/profile')
@login_required
def profile():
    total_preds = PredictionHistory.query.filter_by(user_id=current_user.id).count()
    churn_preds = PredictionHistory.query.filter_by(
        user_id=current_user.id, prediction='Churn').count()

    return render_template('profile.html',
                           total_preds=total_preds,
                           churn_preds=churn_preds)

from flask import Blueprint, render_template
from flask_login import login_required

eda_bp = Blueprint('eda', __name__)


@eda_bp.route('/eda')
@login_required
def eda_dashboard():
    return render_template('eda.html')


@eda_bp.route('/model-comparison')
@login_required
def model_comparison():
    # these metrics are from the training notebook
    # logistic regression results
    lr_metrics = {
        'accuracy': 80.6,
        'precision': 67.2,
        'recall': 56.8,
        'f1': 61.6
    }

    # random forest results
    rf_metrics = {
        'accuracy': 79.4,
        'precision': 64.8,
        'recall': 49.6,
        'f1': 56.2
    }

    # confusion matrix values (for display)
    lr_cm = [[888, 120], [149, 196]]
    rf_cm = [[923, 85], [196, 149]]

    return render_template('model_comparison.html',
                           lr=lr_metrics,
                           rf=rf_metrics,
                           lr_cm=lr_cm,
                           rf_cm=rf_cm)

import joblib
import os

# cache loaded models so we don't reload every request
_models = {}


def get_model(name='logistic'):
    """Load and cache a model by name ('logistic' or 'rf')."""
    if name in _models:
        return _models[name]

    paths = {
        'logistic': os.path.join('models', 'logistic_model.pkl'),
        'rf': os.path.join('models', 'random_forest_model.pkl')
    }

    if name not in paths:
        raise ValueError(f"Unknown model: {name}")

    path = paths[name]
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found: {path}. Run train_models.py first.")

    model = joblib.load(path)
    _models[name] = model
    return model

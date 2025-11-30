from pathlib import Path
import joblib

MODEL_DIR = Path("models")

_vectorizer = None
_model = None

def _load():
    global _vectorizer, _model
    if _vectorizer is None or _model is None:
        _vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.joblib")
        _model = joblib.load(MODEL_DIR / "fake_job_classifier.joblib")

def predict_fake_probability(job_text: str) -> float:
    """
    Returns probability that the job posting is fake (0.0 - 1.0)
    """
    _load()
    text = job_text or ""
    X_vec = _vectorizer.transform([text])
    # Assume labels are ['fake', 'legit'] – check order
    proba = _model.predict_proba(X_vec)[0]
    classes = list(_model.classes_)
    fake_index = classes.index("fake")
    return float(proba[fake_index])

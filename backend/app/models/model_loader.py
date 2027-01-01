import joblib
from pathlib import Path


ARTIFACTS_DIR = Path(__file__).resolve().parents[2] / "artifacts"

MODEL_PATH = ARTIFACTS_DIR / "house_price_model.pkl"
SCALER_PATH = ARTIFACTS_DIR / "scaler.pkl"
FEATURE_NAMES_PATH = ARTIFACTS_DIR / "feature_names.pkl"
DEFAULT_FEATURES_PATH = ARTIFACTS_DIR / "default_features.pkl"


model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
feature_names = joblib.load(FEATURE_NAMES_PATH)
default_features = joblib.load(DEFAULT_FEATURES_PATH)
# House Price Prediction

A machine-learning house-price estimator with a FastAPI backend, a static HTML/CSS/JavaScript frontend, saved model artifacts, and the original training notebook.

## Features

- House price prediction using machine learning
- Interactive web interface
- FastAPI backend
- HTML, CSS, and JavaScript frontend
- Data preprocessing and feature engineering
- Trained model integration
- Responsive user interface

## Project structure

```text
.
├── .vscode/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── models/
│   │       └── model_loader.py
│   ├── artifacts/
│   │   ├── default_features.pkl
│   │   ├── feature_names.pkl
│   │   ├── house_price_model.pkl
│   │   └── scaler.pkl
│   ├── requirements.txt
│   └── .python-version
├── data/
│   └── raw/
├── frontend/
│   ├── assets/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── index.html
├── notebooks/
│   └── house_price_prediction.ipynb
├── outputs/
│   └── submission.csv
├── .gitignore
└── README.md
```

`data/raw/` holds the supplied dataset and its description. `backend/artifacts/` contains the trained model and feature/scaling data consumed by the API. `outputs/` stores generated deliverables such as the submission CSV. `notebooks/` contains the original analysis notebook. The notebook uses the project data/artifact/output paths regardless of whether it is launched from the project root or `notebooks/`.

No `processed/`, `external/`, `services/`, `schemas/`, `core/`, or `tests/` directories are created yet: the current project does not use them. They can be introduced when there is actual processed/external data, separated service or schema code, shared configuration, or a test suite to place there.

The existing virtual environment remains at `backend/.venv/`; it is local-only and ignored by Git. It was not relocated because virtual environments can contain machine-specific absolute paths.

## Run locally

In PowerShell, from the project root:

1. If `backend/.venv/` is not present, create the environment and install dependencies:

   ```powershell
   py -m venv backend/.venv
   backend/.venv/Scripts/python.exe -m pip install -r backend/requirements.txt
   ```

2. Start the API:

   ```powershell
   Set-Location backend
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
   ```

   The API is available at `http://127.0.0.1:8000`; its health endpoint is `/` and prediction endpoint is `POST /predict`.

3. In a second terminal at the project root, serve the frontend:

   ```powershell
   python -m http.server 5500 --directory frontend
   ```

   Open `http://127.0.0.1:5500`. When served from localhost, the frontend targets the local API. On a non-local host it retains the existing hosted API URL.

## Technologies

Python, FastAPI, Uvicorn, pandas, NumPy, scikit-learn, joblib, HTML, CSS, JavaScript, and Jupyter Notebook.

## AI-assisted development

AI tools assisted with frontend and backend development, integration, debugging, and code suggestions. The developer integrated and configured the components, tested the application, connected the machine-learning model, and made the final implementation decisions.

## Developer


**Kalamuddin Khan**

Computer Engineering Student

## Note

The returned price is an estimate produced by the trained model and may differ from actual market value.

# 🌾 Commodity Price Prediction (Flask API)

A **Flask** web application that predicts agricultural commodity prices (Mustard, Rice, Wheat) using a trained machine learning model.

## Input Features
- **Commodity** (`Mustard`, `Rice`, `Wheat`)
- **Variety** (`Common`, `Dara`, `Fine(Basmati)`, `III`, `Sarson(Black)`)
- **Grade** (`FAQ`, `Non-FAQ`)
- **Date** (`day`, `month`, `year`)

## Files
- `main.py` — Flask server and prediction endpoint.
- `price_prediction_model (2).joblib` — Trained regression model.
- `model_columns (1).json` — One-hot encoded feature schema.
- `main (3).ipynb` — Training notebook.
- `templates/` — HTML form template.
- `requirements.txt` — Python dependencies.

## Run Locally
```bash
pip install -r requirements.txt
python main.py
```
Then open `http://127.0.0.1:5000`.

## Deployment Status
**Not deployed** (local Flask app).

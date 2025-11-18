from flask import Flask, request, render_template, jsonify
import joblib
import pandas as pd
import json

app = Flask(__name__)
model = joblib.load('price_prediction_model (2).joblib')
with open("model_columns (1).json", 'r') as f:
    model_columns = json.load(f) 


@app.route('/',methods=['GET','POST'])
def predict():
    message = None
    if request.method == 'POST':
        
        data = {
            'Commodity': request.form.get('commodity'),
            'Variety': request.form.get('variety'),
            'Grade': request.form.get('grade'),
            'day': int(request.form.get('day')),
            'month': int(request.form.get('month')),
            'year': int(request.form.get('year'))
        }
        
        df = pd.DataFrame([data])
        
        df_encoded = pd.get_dummies(df)
        
        df_encoded = df_encoded.reindex(columns=model_columns, fill_value=0)
        
        
        pred = model.predict(df_encoded)[0]
        message = f'Predicted Price: <b>{pred:.2f}</b>'
        
    return render_template("index.html", message=message)
       
  

if __name__ == '__main__':
    app.run(debug=True)

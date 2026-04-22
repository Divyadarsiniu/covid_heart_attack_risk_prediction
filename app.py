from flask import Flask,render_template,request,jsonify
import numpy as np
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl","rb"))
scaler = pickle.load(open("scaler.pkl","rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict',methods=["POST"])
def predict():

    data = request.json

    values = list(data.values())

    values = np.array(values).reshape(1,-1)

    values = scaler.transform(values)

    prediction = model.predict(values)[0]

    if prediction == 1:
        result = "High Risk of Fatal Heart Attack"
    else:
        result = "Low Risk"

    return jsonify({"prediction":result})

if __name__ == "__main__":
    app.run(debug=True)
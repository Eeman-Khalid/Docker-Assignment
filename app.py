from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# load model
with open("model.pkl", "rb") as f:
    m, c = pickle.load(f)

@app.route("/")
def home():
    return "ML API Running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    x = data["input"]

    y = m * x + c

    return jsonify({
        "input": x,
        "prediction": y
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
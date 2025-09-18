from flask import Flask, request, jsonify
from ai_rules import analyze_water

app = Flask(__name__)

@app.route("/")
def home():
    return "Smart Water AI Backend Running ✅"

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    result = analyze_water(data)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)

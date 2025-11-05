from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("calculator.html")

@app.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.get_json()
    expression = data.get("expression", "")
    try:
        result = str(eval(expression, {"__builtins__": None}, vars(math)))
    except Exception:
        result = "Error"
    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)
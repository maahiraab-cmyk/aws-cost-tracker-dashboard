from flask import Flask, render_template, jsonify
from services.dynamodb_service import get_dashboard_data

app = Flask(__name__)


@app.route("/")
def dashboard():
    data = get_dashboard_data()
    return render_template("dashboard.html", data=data)


@app.route("/api/refresh")
def refresh():
    """Lets the frontend poll for fresh data without a full page reload."""
    data = get_dashboard_data()
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)

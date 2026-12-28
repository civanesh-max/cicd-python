from flask import Flask, jsonify, request

from cart import cart_total

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/total")
def total():
    data = request.get_json()
    try:
        amount = cart_total(data["items"], data.get("discount", 0))
    except ValueError as error:
        return jsonify(error=str(error)), 400
    return jsonify(total=amount)

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Database setup
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "finance.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# Model
class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(10), nullable=False)  # income/expense
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    note = db.Column(db.String(200), nullable=True)

# Routes
@app.route("/transactions", methods=["POST"])
def add_transaction():
    data = request.json
    new_transaction = Transaction(
        amount=data["amount"],
        type=data["type"],
        category=data["category"],
        date=data["date"],
        note=data.get("note", "")
    )
    db.session.add(new_transaction)
    db.session.commit()
    return jsonify({"message": "Transaction added!"}), 201

@app.route("/transactions", methods=["GET"])
def get_transactions():
    transactions = Transaction.query.all()
    return jsonify([
        {
            "id": t.id,
            "amount": t.amount,
            "type": t.type,
            "category": t.category,
            "date": t.date,
            "note": t.note
        } for t in transactions
    ])

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host="0.0.0.0", port=5000, debug=True)

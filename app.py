from flask import Flask, request, jsonify
from flask_migrate import Migrate
from models import db, Transaction
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def home():
    return {"message": "API is running with DB"}

# Create a transaction
@app.route('/transactions', methods=['POST'])
def add_transaction():
    data = request.json
    new_txn = Transaction(
        amount=data['amount'],
        type=data['type'],
        category=data['category'],
        date=datetime.strptime(data['date'], "%Y-%m-%d").date(),  # parse string → date
        note=data.get('note')
    )
    db.session.add(new_txn)
    db.session.commit()
    return jsonify({"message": "Transaction added successfully"}), 201

# Get all transactions
@app.route('/transactions', methods=['GET'])
def get_transactions():
    transactions = Transaction.query.all()
    result = []
    for t in transactions:
        result.append({
            "id": t.id,
            "amount": t.amount,
            "type": t.type,
            "category": t.category,
            "date": str(t.date),
            "note": t.note
        })
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)

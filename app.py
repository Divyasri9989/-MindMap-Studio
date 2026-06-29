from flask import Flask, jsonify, request
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
cards = [
 {"id": 1, "title": "Design UI", "status": "To Do"},
 {"id": 2, "title": "Create Flask API", "status": "To Do"},
 {"id": 3, "title": "Connect MongoDB", "status": "In Progress"},
 {"id": 4, "title": "Project Planning", "status": "Done"}
]
@app.route('/')
def home():
 return "MindMap Studio Backend Running"
@app.route('/cards', methods=['GET'])
def get_cards():
 return jsonify(cards)
@app.route('/cards/<int:id>', methods=['PUT'])
def update_card(id):
 data = request.json
 for card in cards:
 if card["id"] == id:
 card["status"] = data["status"]
 return jsonify({
 "message": "Card updated successfully",
 "card": card
 })
 return jsonify({"message": "Card not found"}), 404
if __name__ == '__main__':
 app.run(debug=True)

from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
CORS(app)

client = MongoClient("mongodb://localhost:27017/")
db = client["campus_study_scheduler"]
sessions = db["sessions"]

def serialize(doc):
    doc["_id"] = str(doc["_id"])
    return doc

@app.get("/sessions")
def get_sessions():
    return jsonify([serialize(s) for s in sessions.find()])

@app.post("/sessions")
def add_session():
    data = request.json
    data["completed"] = False
    result = sessions.insert_one(data)
    data["_id"] = str(result.inserted_id)
    return jsonify(data), 201

@app.patch("/sessions/<id>")
def complete_session(id):
    sessions.update_one({"_id": ObjectId(id)}, {"$set": {"completed": True}})
    return jsonify({"status": "ok"})

@app.delete("/sessions/<id>")
def delete_session(id):
    sessions.delete_one({"_id": ObjectId(id)})
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)

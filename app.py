from flask import Flask, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__)

# Load JSON data
data_path = os.path.join(os.path.dirname(__file__), "data.json")
with open(data_path, "r") as f:
    DATA = json.load(f)

# Serve HTML file
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# API to generate syllabus
@app.route("/api/generate", methods=["POST"])
def generate():
    try:
        # Get career focus from request
        career_focus = request.json.get("career_focus", "Software")
        
        # Get base syllabus
        syllabus = DATA["base_syllabus"]
        
        # Get recommendations based on career focus
        # Handle both "Data" and "Data Science" keys
        internships = DATA["internships"].get(career_focus, DATA["internships"].get("Data", []))
        projects = DATA["projects"].get(career_focus, DATA["projects"].get("Data", []))
        
        # Return response
        return jsonify({
            "career_focus": career_focus,
            "syllabus": syllabus,
            "recommended_internships": internships,
            "recommended_projects": projects
        })
    
    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

# Health check endpoint
@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
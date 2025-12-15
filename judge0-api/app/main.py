from flask import Flask, request, jsonify
from config.config import settings
 
app = Flask(__name__)
app.config.from_object(settings)
 
# In-memory storage for submissions (in production, use a database)
submissions = {}

@app.route('/', methods=['GET'])
def welcome():
    return jsonify({
        "message": "Welcome to the Judge0 API",
        "endpoints": {
            "submit_code": "POST /submit",
            "get_status": "GET /status/<submission_id>",
            "update_status": "PATCH /status/<submission_id>",
            "get_tasks": "GET /tasks"
        }
    }), 200
 
@app.route('/submit', methods=['POST'])
def submit_code():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    # Extract required fields
    source_code = data.get('source_code')
    language_id = data.get('language_id')
    
    if not source_code or not language_id:
        return jsonify({"error": "Missing source_code or language_id"}), 400
    
    # Generate a simple submission ID (in production, use UUID)
    import time
    submission_id = str(int(time.time() * 1000))
    
    # Store submission
    submissions[submission_id] = {
        "source_code": source_code,
        "language_id": language_id,
        "status": "queued"
    }
    
    return jsonify({
        "message": "Code submitted successfully!",
        "submission_id": submission_id
    }), 201

@app.route('/status/<submission_id>', methods=['GET'])
def get_status(submission_id):
    # Check if submission exists
    if submission_id not in submissions:
        return jsonify({"error": "Submission not found"}), 404
    
    submission = submissions[submission_id]
    return jsonify({
        "submission_id": submission_id,
        "status": submission["status"],
        "language_id": submission.get("language_id"),
        "stdout": submission.get("stdout", ""),
        "stderr": submission.get("stderr", ""),
        "exit_code": submission.get("exit_code", 0)
    }), 200

@app.route('/status/<submission_id>', methods=['PATCH'])
def update_status(submission_id):
    # Check if submission exists
    if submission_id not in submissions:
        return jsonify({"error": "Submission not found"}), 404
    
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    # Update status if provided
    status = data.get('status')
    if status:
        submissions[submission_id]["status"] = status
    
    # Update output fields if provided
    stdout = data.get('stdout')
    if stdout is not None:
        submissions[submission_id]["stdout"] = stdout
        
    stderr = data.get('stderr')
    if stderr is not None:
        submissions[submission_id]["stderr"] = stderr
        
    exit_code = data.get('exit_code')
    if exit_code is not None:
        submissions[submission_id]["exit_code"] = exit_code
    
    return jsonify({"message": "Status updated successfully"}), 200

@app.route('/tasks', methods=['GET'])
def get_tasks():
    # Return all queued submissions
    queued_submissions = [
        {
            "id": submission_id,
            "source_code": submission["source_code"],
            "language_id": submission["language_id"]
        }
        for submission_id, submission in submissions.items()
        if submission["status"] == "queued"
    ]
    return jsonify(queued_submissions), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

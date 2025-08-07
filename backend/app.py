from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid

app = Flask(__name__)
CORS(app) 

tasks_db = {
    "task123": {"id": "task123", "title": "Buy groceries", "description": "Milk, eggs, bread"},
    "task456": {"id": "task456", "title": "Finish report", "description": "Complete Q3 financial report"}
}


comments_db = {
    "task123": [
        {"id": "comment_a1", "author": "Alice", "text": "Don't forget the organic milk!"},
        {"id": "comment_b2", "author": "Bob", "text": "Also pick up some cheese."}
    ],
    "task456": [
        {"id": "comment_c3", "author": "Charlie", "text": "Need to include sales figures."}
    ]
}

@app.route('/tasks', methods=['GET'])
def get_all_tasks():
    """
    Get all tasks.
    """
    return jsonify(list(tasks_db.values())), 200

@app.route('/tasks', methods=['POST'])
def add_task():
    """
    Add a new task.
    Requires 'title' and 'description' in the request body.
    """
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Missing 'title' in request body"}), 400

    new_task_id = str(uuid.uuid4())
    new_task = {
        "id": new_task_id,
        "title": data['title'],
        "description": data.get('description', '') 
    }
    tasks_db[new_task_id] = new_task
    return jsonify(new_task), 201

@app.route('/tasks/<string:task_id>', methods=['PUT'])
def update_task(task_id):
    """
    Update an existing task.
    Requires 'title' or 'description' (or both) in the request body.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided for update"}), 400

    if 'title' in data:
        tasks_db[task_id]['title'] = data['title']
    if 'description' in data:
        tasks_db[task_id]['description'] = data['description']

    return jsonify(tasks_db[task_id]), 200

@app.route('/tasks/<string:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """
    Delete a specific task.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404
    
    deleted_task = tasks_db.pop(task_id)
    
    comments_db.pop(task_id, None)
    
    return jsonify({"message": "Task and associated comments deleted", "id": deleted_task["id"]}), 200


def find_comment(task_id, comment_id):
    if task_id not in comments_db:
        return None, None
    for i, comment in enumerate(comments_db[task_id]):
        if comment["id"] == comment_id:
            return comment, i
    return None, None


@app.route('/tasks/<string:task_id>/comments', methods=['GET'])
def get_comments(task_id):
    """
    Get all comments for a specific task.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404
    
    return jsonify(comments_db.get(task_id, [])), 200

@app.route('/tasks/<string:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    """
    Add a new comment to a specific task.
    Requires 'author' and 'text' in the request body.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json()
    if not data or 'author' not in data or 'text' not in data:
        return jsonify({"error": "Missing 'author' or 'text' in request body"}), 400

    new_comment = {
        "id": str(uuid.uuid4()),  
        "author": data['author'],
        "text": data['text']
    }

    if task_id not in comments_db:
        comments_db[task_id] = []
    comments_db[task_id].append(new_comment)
    
    return jsonify(new_comment), 201

@app.route('/tasks/<string:task_id>/comments/<string:comment_id>', methods=['PUT'])
def update_comment(task_id, comment_id):
    """
    Update an existing comment for a specific task.
    Requires 'author' or 'text' (or both) in the request body.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404

    comment, index = find_comment(task_id, comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided for update"}), 400

    if 'author' in data:
        comments_db[task_id][index]['author'] = data['author']
    if 'text' in data:
        comments_db[task_id][index]['text'] = data['text']
    
    return jsonify(comments_db[task_id][index]), 200

@app.route('/tasks/<string:task_id>/comments/<string:comment_id>', methods=['DELETE'])
def delete_comment(task_id, comment_id):
    """
    Delete a specific comment from a task.
    """
    if task_id not in tasks_db:
        return jsonify({"error": "Task not found"}), 404

    comment, index = find_comment(task_id, comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    deleted_comment = comments_db[task_id].pop(index)
    return jsonify({"message": "Comment deleted", "id": deleted_comment["id"]}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)


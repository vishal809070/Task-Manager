import unittest
import json
from app import app, tasks_db, comments_db 

class CommentAPITestCase(unittest.TestCase):

    def setUp(self):
        """
        Set up the test client and clear/reset the databases before each test.
        """
        self.app = app.test_client()
        self.app.testing = True
        
        
        comments_db.clear()
        comments_db["task123"] = [
            {"id": "comment_test_1", "author": "Test Author 1", "text": "Initial comment for task123."},
            {"id": "comment_test_2", "author": "Test Author 2", "text": "Another comment for task123."}
        ]
        comments_db["task456"] = [
            {"id": "comment_test_3", "author": "Test Author 3", "text": "Comment for task456."}
        ]
        
        tasks_db.clear()
        tasks_db["task123"] = {"id": "task123", "title": "Buy groceries", "description": "Milk, eggs, bread"}
        tasks_db["task456"] = {"id": "task456", "title": "Finish report", "description": "Complete Q3 financial report"}


    def test_get_comments_for_existing_task(self):
        """Test retrieving comments for an existing task."""
        response = self.app.get('/tasks/task123/comments')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['author'], 'Test Author 1')
        self.assertEqual(data[1]['text'], 'Another comment for task123.')

    def test_get_comments_for_non_existing_task(self):
        """Test retrieving comments for a non-existing task."""
        response = self.app.get('/tasks/nonexistent_task/comments')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Task not found", data["error"])

    def test_get_comments_for_task_with_no_comments(self):
        """Test retrieving comments for an existing task that has no comments."""
        tasks_db["task789"] = {"id": "task789", "title": "New Task", "description": "No comments yet"}
        response = self.app.get('/tasks/task789/comments')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data), 0)

    def test_add_comment_to_existing_task(self):
        """Test adding a new comment to an existing task."""
        new_comment_data = {"author": "New User", "text": "This is a new comment."}
        response = self.app.post(
            '/tasks/task123/comments',
            data=json.dumps(new_comment_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertIn('id', data)
        self.assertEqual(data['author'], 'New User')
        self.assertEqual(data['text'], 'This is a new comment.')

        self.assertEqual(len(comments_db["task123"]), 3)

    def test_add_comment_to_non_existing_task(self):
        """Test adding a comment to a non-existing task."""
        new_comment_data = {"author": "New User", "text": "This is a new comment."}
        response = self.app.post(
            '/tasks/nonexistent_task/comments',
            data=json.dumps(new_comment_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Task not found", data["error"])

    def test_add_comment_with_missing_data(self):
        """Test adding a comment with missing required fields."""
        response = self.app.post(
            '/tasks/task123/comments',
            data=json.dumps({"author": "Incomplete"}), 
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.data)
        self.assertIn("Missing 'author' or 'text'", data["error"])

    def test_update_comment_existing(self):
        """Test updating an existing comment."""
        update_data = {"text": "Updated comment text."}
        response = self.app.put(
            '/tasks/task123/comments/comment_test_1',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['text'], 'Updated comment text.')
        self.assertEqual(comments_db["task123"][0]['text'], 'Updated comment text.')

    def test_update_comment_non_existing(self):
        """Test updating a non-existing comment."""
        update_data = {"text": "Updated comment text."}
        response = self.app.put(
            '/tasks/task123/comments/nonexistent_comment',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Comment not found", data["error"])

    def test_update_comment_for_non_existing_task(self):
        """Test updating a comment for a non-existing task."""
        update_data = {"text": "Updated comment text."}
        response = self.app.put(
            '/tasks/nonexistent_task/comments/comment_test_1',
            data=json.dumps(update_data),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Task not found", data["error"])

    def test_delete_comment_existing(self):
        """Test deleting an existing comment."""
        response = self.app.delete('/tasks/task123/comments/comment_test_1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn("Comment deleted", data["message"])
        self.assertEqual(data["id"], "comment_test_1")
        self.assertEqual(len(comments_db["task123"]), 1) 

    def test_delete_comment_non_existing(self):
        """Test deleting a non-existing comment."""
        response = self.app.delete('/tasks/task123/comments/nonexistent_comment')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Comment not found", data["error"])

    def test_delete_comment_for_non_existing_task(self):
        """Test deleting a comment for a non-existing task."""
        response = self.app.delete('/tasks/nonexistent_task/comments/comment_test_1')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn("Task not found", data["error"])

if __name__ == '__main__':
    unittest.main()

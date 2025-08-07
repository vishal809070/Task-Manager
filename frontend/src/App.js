
import React, { useState, useEffect } from 'react';
import TaskList from './TaskList';
import TaskForm from './TaskForm';

// Base URL for our Flask backend
const API_URL = 'http://localhost:5000/tasks';

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [editingTask, setEditingTask] = useState(null); 
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  
  const fetchTasks = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await fetch(API_URL);
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const fetchedTasks = await response.json();
      setTasks(fetchedTasks);
    } catch (err) {
      setError('Failed to fetch tasks: ' + err.message);
    } finally {
      setIsLoading(false);
    }
  };

  
  useEffect(() => {
    fetchTasks();
  }, []);

  const handleAddTask = async (task) => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(task),
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const newTask = await response.json();
      setTasks(prevTasks => [...prevTasks, newTask]);
    } catch (err) {
      setError('Failed to add task: ' + err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleUpdateTask = async (updatedTask) => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await fetch(`${API_URL}/${updatedTask.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(updatedTask),
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      const result = await response.json();
      setTasks(prevTasks => prevTasks.map(task =>
        task.id === updatedTask.id ? result : task
      ));
      setEditingTask(null);
    } catch (err) {
      setError('Failed to update task: ' + err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteTask = async (id) => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await fetch(`${API_URL}/${id}`, {
        method: 'DELETE',
      });
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      await response.json();
      setTasks(prevTasks => prevTasks.filter(task => task.id !== id));
    } catch (err) {
      setError('Failed to delete task: ' + err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const startEditing = (task) => {
    setEditingTask(task);
  };

  const cancelEditing = () => {
    setEditingTask(null);
  };

  return (
    <div className="min-h-screen bg-gray-100 p-4 font-sans antialiased flex flex-col items-center">
      <div className="bg-white p-6 rounded-xl shadow-lg w-full max-w-2xl">
        <h1 className="text-3xl font-bold text-gray-800 mb-6 text-center">Task Manager 🚀</h1>

        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-md relative mb-4" role="alert">
            <strong className="font-bold">Error!</strong>
            <span className="block sm:inline"> {error}</span>
          </div>
        )}

        <TaskForm
          onSubmit={editingTask ? handleUpdateTask : handleAddTask}
          initialData={editingTask}
          onCancel={cancelEditing}
          isSubmitting={isLoading}
        />

        {isLoading && (
          <div className="flex justify-center items-center py-4">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-gray-900"></div>
            <p className="ml-3 text-gray-600">Loading tasks...</p>
          </div>
        )}

        <TaskList
          tasks={tasks}
          onEdit={startEditing}
          onDelete={handleDeleteTask}
        />
      </div>
    </div>
  );
}

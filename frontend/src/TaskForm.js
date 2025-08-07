import React, { useState, useEffect } from 'react';

export default function TaskForm({ onSubmit, initialData, onCancel, isSubmitting }) {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');

  useEffect(() => {
    if (initialData) {
      setTitle(initialData.title);
      setDescription(initialData.description);
    } else {
      setTitle('');
      setDescription('');
    }
  }, [initialData]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!title.trim()) {
      alert('Task title cannot be empty.'); 
    }
    onSubmit({ ...initialData, title, description });
    if (!initialData) { 
      setTitle('');
      setDescription('');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="bg-white p-6 rounded-lg shadow-md border border-gray-200 mb-6">
      <h2 className="text-2xl font-semibold text-gray-700 mb-4">{initialData ? 'Edit Task' : 'Add New Task'}</h2>
      <div className="mb-4">
        <label htmlFor="title" className="block text-gray-700 text-sm font-bold mb-2">
          Title:
        </label>
        <input
          type="text"
          id="title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          className="shadow appearance-none border rounded-md w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-400 focus:border-transparent"
          placeholder="e.g., Buy groceries"
          required
        />
      </div>
      <div className="mb-6">
        <label htmlFor="description" className="block text-gray-700 text-sm font-bold mb-2">
          Description:
        </label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          rows="3"
          className="shadow appearance-none border rounded-md w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-blue-400 focus:border-transparent"
          placeholder="e.g., Milk, eggs, bread, cheese"
        ></textarea>
      </div>
      <div className="flex items-center justify-between">
        <button
          type="submit"
          className={`px-6 py-2 rounded-md shadow-md transition duration-200 ease-in-out transform hover:scale-105 focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-opacity-75
            ${isSubmitting ? 'bg-gray-400 cursor-not-allowed' : 'bg-green-500 text-white hover:bg-green-600'}`}
          disabled={isSubmitting}
        >
          {isSubmitting ? (initialData ? 'Updating...' : 'Adding...') : (initialData ? 'Update Task' : 'Add Task')}
        </button>
        {initialData && (
          <button
            type="button"
            onClick={onCancel}
            className={`ml-4 px-6 py-2 bg-gray-300 text-gray-800 rounded-md shadow-md hover:bg-gray-400 transition duration-200 ease-in-out transform hover:scale-105 focus:outline-none focus:ring-2 focus:ring-gray-400 focus:ring-opacity-75
              ${isSubmitting ? 'cursor-not-allowed' : ''}`}
            disabled={isSubmitting}
          >
            Cancel
          </button>
        )}
      </div>
    </form>
  );
}

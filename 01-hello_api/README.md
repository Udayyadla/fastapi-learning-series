# 01 - Hello API (FastAPI Basics)

This is the first mini-project in the **fastapi-learning-series**.  
It teaches the basics of FastAPI including endpoints, path parameters, and POST requests.

---

## 📋 Project Overview

A simple FastAPI application demonstrating fundamental API concepts with basic endpoints for greeting users and performing arithmetic operations.

## Features

### 1. GET `/`
- **Description**: Basic hello world endpoint
- **Response**:
```json
{"message": "Hello World"}
```

### 2. GET `/welcome/{name}`
- **Description**: Personalized greeting using path parameters
- **Path Parameter**: `name` - The name to greet
- **Response**:
```json
{"message": "Hello Uday"}
```

### 3. POST `/add`
- **Description**: Adds two numbers provided in the request body
- **Request Body**:
```json
{
  "a": 10,
  "b": 5
}
```
- **Response**:
```json
{
  "a": 10,
  "b": 5,
  "sum": 15
}
```

## 🛠️ Technologies Used

- **FastAPI** - Modern, fast web framework for building APIs
- **Python** - Programming language
- **Pydantic** - Data validation using Python type annotations

## 📚 Learning Objectives

- Setting up basic FastAPI application
- Creating GET and POST endpoints
- Working with path parameters
- Handling request bodies
- Understanding JSON serialization

## 🔧 Installation & Setup

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```
3. Run the application:
   ```bash
   uvicorn main:app --reload
   ```
4. Access the API at `http://localhost:8000`

## 📖 API Documentation

FastAPI automatically generates interactive API documentation:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

**Part of the fastapi-learning-series** · Building blocks for mastering FastAPI development
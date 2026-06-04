# AI-Powered Task & Knowledge Management System

## Overview

This project is an AI-powered Task & Knowledge Management System built using Django REST Framework and React.js.

The system allows administrators to upload knowledge documents, assign tasks to users, and maintain activity logs. Users can search documents using semantic AI search and update task statuses.

---

## Features

### Authentication & RBAC

* JWT Authentication
* Role-Based Access Control (Admin/User)
* Protected APIs

### Document Management

* Upload `.txt` documents
* Store document metadata
* Document listing

### AI Semantic Search

* SentenceTransformer embeddings (`all-MiniLM-L6-v2`)
* FAISS vector database
* Semantic similarity search
* Search history tracking

### Task Management

Admin:

* Create tasks
* Assign tasks

User:

* View assigned tasks
* Update task status (Pending → Completed)

### Dynamic Filtering

Examples:

* `/tasks/?status=Pending`
* `/tasks/?status=Completed`
* `/tasks/?assigned_to=1`

### Activity Logging

Tracks:

* User Login
* Document Upload
* Search Activity
* Task Updates

### Analytics Dashboard

Displays:

* Total Tasks
* Completed Tasks
* Pending Tasks
* Total Searches
* Most Searched Query

---

## Tech Stack

### Backend

* Python
* Django
* Django REST Framework
* JWT Authentication
* FAISS
* SentenceTransformers

### Frontend

* React.js
* Axios
* React Router

### Database

* SQLite

---

## Project Structure

backend/

* accounts/
* tasks/
* documents/
* search/
* analytics/
* logs/

frontend/

* components/
* pages/
* services/

---

## Setup Instructions

### Backend

```bash
cd backend

pip install -r requirements.txt

python manage.py makemigrations

python manage.py migrate

python manage.py runserver
```

### Frontend

```bash
cd frontend

npm install

npm start
```

---

## API Endpoints

Authentication

* POST `/auth/login/`

Documents

* GET `/documents/`
* POST `/documents/upload/`

Tasks

* GET `/tasks/`
* POST `/tasks/create/`
* PATCH `/tasks/<id>/`

Search

* POST `/search/`

Analytics

* GET `/analytics/`

---

## AI Search Workflow

1. Admin uploads document
2. Document text converted into embeddings
3. Embeddings stored in FAISS
4. User enters search query
5. Query converted into embedding
6. FAISS retrieves relevant documents
7. Matching results displayed



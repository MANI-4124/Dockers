# Dockerized FastAPI Customer API

## Overview

This project is a Customer Management API built using FastAPI and PostgreSQL. The application is fully containerized using Docker and Docker Compose.

The API allows users to create customer records and retrieve customer information from a PostgreSQL database.

The purpose of this project is to demonstrate:

* REST API development using FastAPI
* Database integration using PostgreSQL
* ORM usage with SQLAlchemy
* Request validation using Pydantic
* Containerization using Docker
* Multi-container orchestration using Docker Compose

---

## Features

* Create a new customer
* Retrieve customer details by ID
* Store customer data in PostgreSQL
* Automatic request validation using Pydantic
* Interactive API documentation using Swagger UI
* Fully containerized deployment
* Cross-platform support (Windows, macOS, Linux)

---

## Tech Stack

### Backend

* Python 3.11
* FastAPI
* Pydantic

### Database

* PostgreSQL 16

### ORM

* SQLAlchemy

### Containerization

* Docker
* Docker Compose

---

## Architecture

```text
Client
   │
   ▼
FastAPI Container
   │
   ▼
SQLAlchemy ORM
   │
   ▼
PostgreSQL Container
```

Docker Compose manages communication between the FastAPI and PostgreSQL containers through an internal Docker network.

---

## Project Structure

```text
.
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── main.py
├── database.py
├── models.py
├── requirements.txt
└── README.md
```

### File Description

| File               | Purpose                               |
| ------------------ | ------------------------------------- |
| main.py            | FastAPI application and API endpoints |
| database.py        | Database connection configuration     |
| models.py          | SQLAlchemy database models            |
| Dockerfile         | Defines FastAPI container image       |
| docker-compose.yml | Runs FastAPI and PostgreSQL together  |
| requirements.txt   | Python dependencies                   |
| README.md          | Project documentation                 |

---

## Prerequisites

Before running the project, install:

* Docker Desktop

Supported Platforms:

* Windows
* macOS
* Linux

Verify installation:

```bash
docker --version
docker compose version
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/MANI-4124/Dockers.git
cd Dockers
```

### 2. Build and Start Containers

```bash
docker compose up --build
```

This command:

* Builds the FastAPI image
* Pulls the PostgreSQL image
* Creates containers
* Creates a Docker network
* Starts both services

---

## Access the Application

### Swagger UI

Open:

```text
http://localhost:8000/docs
```

Swagger UI provides interactive API documentation and allows testing endpoints directly from the browser.

### OpenAPI Specification

```text
http://localhost:8000/openapi.json
```

---

## API Endpoints

### Home Endpoint

#### Request

```http
GET /
```

#### Response

```json
{
  "message": "Customer API"
}
```

---

### Create Customer

#### Request

```http
POST /customer
```

#### Request Body

```json
{
  "id": 101,
  "name": "Manideep",
  "email": "manideep@gmail.com"
}
```

#### Response

```json
{
  "message": "Customer added"
}
```

---

### Get Customer By ID

#### Request

```http
GET /customer/101
```

#### Response

```json
{
  "id": 101,
  "name": "Manideep",
  "email": "manideep@gmail.com"
}
```

---

## Docker Containers

The project uses two containers.

### FastAPI Container

Responsibilities:

* Accept HTTP requests
* Validate input data
* Interact with PostgreSQL
* Return JSON responses

### PostgreSQL Container

Responsibilities:

* Store customer records
* Process database queries
* Persist application data

---

## Docker Concepts Demonstrated

This project demonstrates:

### Docker Images

Images are templates containing:

* Application code
* Runtime environment
* Dependencies
* Configuration

### Docker Containers

Containers are running instances of images.

### Docker Networking

FastAPI communicates with PostgreSQL using Docker Compose networking.

Example:

```python
DATABASE_URL = "postgresql://admin:admin@postgres:5432/customerdb"
```

The hostname `postgres` refers to the PostgreSQL service defined in `docker-compose.yml`.

### Docker Compose

Docker Compose starts and manages multiple containers using a single configuration file.

```bash
docker compose up --build
```

---

## Example Workflow

### Create Customer

```text
POST /customer
      │
      ▼
FastAPI
      │
      ▼
SQLAlchemy
      │
      ▼
PostgreSQL
      │
      ▼
Customer Added
```

### Retrieve Customer

```text
GET /customer/101
      │
      ▼
FastAPI
      │
      ▼
PostgreSQL
      │
      ▼
Customer Returned
```

---

## Learning Outcomes

Through this project, the following concepts were explored:

* Docker Images
* Docker Containers
* Docker Networking
* Docker Compose
* FastAPI Development
* REST API Design
* PostgreSQL Integration
* SQLAlchemy ORM
* Pydantic Validation
* Multi-Container Applications
* API Documentation using Swagger

---

## Future Improvements

Possible enhancements include:

* Update customer endpoint
* Delete customer endpoint
* Database persistence volumes
* Environment variables using `.env`
* Authentication and authorization
* Unit testing
* Deployment to AWS EC2
* CI/CD using GitHub Actions

---

## Author

Manideep Kolisetty

Project created as a Docker, FastAPI, PostgreSQL, and Docker Compose learning exercise.

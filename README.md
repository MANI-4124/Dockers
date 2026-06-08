# Dockerized FastAPI Customer API

This project is a simple Customer API built with FastAPI and containerized using Docker. It uses a PostgreSQL database to store customer information.

## Features

- Create a new customer
- Get customer details by ID

## Tech Stack

- **Backend:** FastAPI, Python
- **Database:** PostgreSQL
- **Containerization:** Docker, Docker Compose

## Prerequisites

- Docker
- Docker Compose

## Getting Started

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/MANI-4124/Dockers.git
    cd Dockers
    ```

2.  **Build and run the application:**
    ```bash
    docker-compose up --build
    ```
    This will start the FastAPI application and the PostgreSQL database.

## API Endpoints

- `GET /`: Returns a welcome message.
- `POST /customer`: Creates a new customer.
- `GET /customer/{customer_id}`: Retrieves a customer by their ID.

## Project Structure

```
.
├── Dockerfile
├── docker-compose.yml
├── main.py
├── models.py
├── database.py
└── requirements.txt
```

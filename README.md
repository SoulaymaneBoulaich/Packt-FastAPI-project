# FastAPI Learning Guide

This repository contains a modern Python backend project designed to demonstrate the core capabilities of **FastAPI** for building high-performance, asynchronous RESTful APIs.

## 🚀 Overview

This project serves as a hands-on guide for learning and applying modern backend engineering concepts. It showcases:
- **Asynchronous Programming:** Using Python's `async`/`await` (demonstrated in `async.py`) to handle non-blocking I/O operations effectively.
- **Advanced Type Hinting:** Leveraging Python 3.9+ type annotations (`Annotated`) to write robust and scalable code.
- **Modular Architecture:** Structured approach with separate modules for database session management, API routing, and business logic services.
- **Interactive API Documentation:** Utilizes `scalar_fastapi` to generate beautiful, interactive OpenAPI documentation.
- **Data Persistence:** Uses a lightweight local SQLite database (`shipments.db`).

## 🛠️ Tools Used
- **Python 3**
- **FastAPI:** High-performance web framework.
- **Uvicorn:** Lightning-fast ASGI web server.
- **SQLite:** Self-contained, lightweight SQL database.
- **Asyncio:** For concurrent code execution.
- **Scalar:** For elegant API documentation.
- **Jupyter Notebooks:** Included `Teachings.ipynb` for experimenting and demonstrating concepts like `Annotated` types.

## 🧠 Why is this relevant for Big Data & AI Engineering?

While Big Data and AI Engineering heavily focus on training machine learning models and processing massive datasets, **those models and data pipelines ultimately need to be served to users and other systems.**

FastAPI has rapidly become the industry standard for deploying AI/ML models in production. Its unbelievable speed, native asynchronous capabilities (perfect for I/O-bound tasks like database queries or model inferences), and built-in data validation via Pydantic make it the ideal framework. 

Understanding how to build a clean, asynchronous web server bridges the gap between data science and software engineering, allowing you to take AI models out of a Jupyter Notebook and package them as scalable, production-ready microservices.

## 💻 Running the Application Locally

1. Install the dependencies (assuming you have a virtual environment set up):
   ```bash
   pip install fastapi uvicorn
   ```
2. Start the development server:
   ```bash
   uvicorn app.main:app --reload
   ```
3. Open your browser and navigate to the Scalar documentation endpoint to interact with the API:
   ```
   http://127.0.0.1:8000/scalar
   ```

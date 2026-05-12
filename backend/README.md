Clinical Logistics Nexus
A robust, full-stack clinical supply chain monitoring system designed for high-integrity pharmaceutical logistics.

🏗️ Architecture
This project implements a Hybrid Microservices Architecture:

Django Backend: Acts as the "System of Record," managing GxP-compliant data in PostgreSQL.

FastAPI Service: A high-performance, asynchronous engine for real-time AI Risk Analysis.

React (Vite) Frontend: (Planned) A modern dashboard for supply chain visibility.

🚀 Technical Highlights
Data Integrity: Uses UUID and DecimalField for precise temperature logging and security.

Scalability: Decoupled services allow independent scaling of the AI engine and the core database.

Container-Ready: Structured for seamless Docker orchestration and CI/CD deployment.

🛠️ Quick Start
1. Database: Create PostgreSQL DB clinical_logistics.

2. Backend: ```bash
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

3. AI Engine:

Bash
uvicorn ai_engine:app --port 8001
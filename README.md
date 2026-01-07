# 🛡️ ShieldMail AI - Enterprise Message Security System

A production-ready, full-stack message security platform that uses Machine Learning to detect spam and phishing attempts across various communication channels (Email, SMS, WhatsApp, Telegram, etc.). Built with **FastAPI**, **React + TypeScript**, and **Docker**.

## 🧱 Architecture

The system follows a modern microservices-adjacent architecture, fully containerized for easy deployment.

```mermaid
graph TD
    User[Clients] -->|HTTP| Nginx[Frontend (Nginx)]
    Nginx -->|Serve Static| React[React App]
    Nginx -->|/api/* Proxy| API[FastAPI Backend]
    API -->|Predict| Model[ML Model (Scikit-Learn)]
    API -->|Store| DB[(SQLite Database)]
```

### Key Components
- **Frontend**: React (Vite) + TypeScript. Uses Nginx as a reverse proxy.
    - *Design*: Glassmorphism UI, Dark Mode, Messaging-Agnostic Inputs.
- **Backend**: FastAPI (Python). Handles prediction logic and feedback storage.
    - *ML Core*: Naive Bayes Classifier (MultinomialNB). Bootstraps with generic spam datasets.
- **Infrastructure**: Docker Compose orchestration.

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose

### Running the System
1. **Clone & Run**:
   ```bash
   docker-compose up --build
   ```
2. **Access the App**:
   - Open [http://localhost:5173](http://localhost:5173).
   - Select Source (e.g., "SMS").
   - Enter message text (e.g., "Win $1000 now").
   - Click **Analyze Message Security**.

### API Usage
**Predict Message:**
```bash
curl -X POST http://localhost:8000/api/predict \
  -H "x-api-key: secret-key-123" \
  -H "Content-Type: application/json" \
  -d '{"message_text": "Congratulations you won a lottery", "source": "email"}'
```

**Get Stats:**
```bash
curl http://localhost:8000/api/stats \
  -H "x-api-key: secret-key-123"
```

## 🛠️ Design Decisions & Trade-offs

1.  **SQLite Implementation**:
    - *Why*: Zero-config persistence, perfect for single-node deployments and demos.
    - *Trade-off*: Not suitable for horizontal scaling (would replace with PostgreSQL).

2.  **Nginx Reverse Proxy**:
    - *Why*: Eliminates CORS issues in production, handles static compression, and provides a single entry point.
    - *Cloud-Ready*: Easier to put behind a Load Balancer.

3.  **ML Model**:
    - *Why*: Naive Bayes is lightweight, fast, and surprisingly effective for text classification baselines.
    - *Trade-off*: Less context-aware than Transformers (BERT/GPT), but orders of magnitude faster/cheaper.

4.  **Auto-Training**:
    - The system bootstraps itself with a dummy dataset if no model is found, ensuring `docker-compose up` always works immediately.

## 🔐 Security Features
- **API Key Authentication**: Simple header-based auth (`x-api-key`) protects endpoints.
- **Input Validation**: Pydantic models ensure correct data types.
- **CORS Handling**: Configured for local dev, but proxied in prod to avoid exposure.

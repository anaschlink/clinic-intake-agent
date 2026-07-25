# 🏥 Clinic Intake Agent

A FastAPI service that extracts structured medical information from free-text patient descriptions using a large language model.

## Overview

This project demonstrates how AI agents can extract structured information from unstructured clinical text. Given a free-text patient description, the service identifies symptoms, urgency level, suggested medical specialty, and red flags — returning clean, structured JSON ready for downstream use.

This kind of pipeline is valuable in healthcare, where efficiency matters and clean structured data can feed future model training or clinical decision support systems.

## Tech Stack

| | Technology | Role |
|---|---|---|
| ⚡ | FastAPI | REST API framework with built-in interactive docs |
| 🤗 | HuggingFace Inference API | LLM inference without infrastructure overhead |
| 🐘 | PostgreSQL | Persistent storage for structured intake records |
| 🐳 | Docker Compose | Single-command local deployment |

## Getting Started

```bash
git clone https://github.com/seu-usuario/clinic-intake-agent
cd clinic-intake-agent
cp .env.example .env
# Add your HF_API_TOKEN to .env
docker compose up --build
```

API available at `http://localhost:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `POST` | `/intake` | Submit a patient description for analysis |
| `GET` | `/intake/{id}` | Retrieve a specific intake by ID |
| `GET` | `/intakes` | List all intakes |

## Example

**Request:**
```json
{
  "raw_text": "I've been having a severe headache for the past 3 days, along with a fever of 39.5°C, stiff neck and sensitivity to light. I took ibuprofen but it didn't help. I'm very worried it might be something serious."
}
```

**Response:**
```json
{
  "id": 1,
  "raw_text": "I've been having a severe headache for the past 3 days, along with a fever of 39.5°C, stiff neck and sensitivity to light. I took ibuprofen but it didn't help. I'm very worried it might be something serious.",
  "symptoms": ["severe headache", "fever", "stiff neck", "sensitivity to light"],
  "urgency": "high",
  "suggested_specialty": "Neurology",
  "red_flags": ["fever", "stiff neck", "sensitivity to light"],
  "summary": "Patient presents with severe headache, high fever, stiff neck, and photophobia, suggestive of meningitis.",
  "created_at": "2026-07-24T23:50:16.183428"
}
```

## Design Decisions

**FastAPI over Django:** FastAPI is the right tool for a focused API service — it's lightweight, fast, and ships with automatic interactive documentation via Swagger UI. Django would add unnecessary complexity for a project with no frontend or admin requirements.

**HuggingFace Inference API over custom NLP:** Using a pre-trained instruction-following model via the HuggingFace Inference API avoids the cost and complexity of training or fine-tuning a model from scratch. The prompt-based approach is also easy to iterate on and swap models without changing application code.

**PostgreSQL over SQLite:** Patient intake data is sensitive. PostgreSQL offers better security, access controls, and production-readiness than SQLite — which is appropriate given the healthcare context this project targets.
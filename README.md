# AI Knowledge Base - v1 Scaffold

This repository contains a v1 starter for an **Internal Docs Assistant**:

- user authentication
- document upload and organization
- background ingestion hooks
- semantic search endpoint shape
- chat endpoint with retrieval context shape

## Stack

- Backend: FastAPI + SQLAlchemy + PostgreSQL
- Queue/cache: Redis
- Vector storage target: pgvector (stubbed integration points included)
- File storage target: S3/MinIO (stubbed integration points included)

## Quick Start

1. Create env file:

```bash
cp backend/.env.example backend/.env
```

2. Start services:

```bash
docker compose up --build
```

3. Open API docs:

- http://localhost:8000/docs

## What is implemented now

- Auth endpoints (`/api/v1/auth/register`, `/api/v1/auth/login`)
- JWT protection dependency
- Collections + document metadata endpoints
- Search/chat endpoints with retrieval pipeline stubs
- Worker entrypoint for async ingestion tasks

## Suggested next steps

1. Add Alembic migrations
2. Implement real file upload storage (MinIO/S3)
3. Add parsing/chunking pipeline in worker
4. Add embedding provider + pgvector queries
5. Add frontend app (React + TypeScript)

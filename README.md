🇺🇸 English | [🇧🇷 Português](README.pt-BR.md)


# 🚀 News API

A FastAPI service for searching Google News, resolving Google's redirect URLs to the original publisher links and optionally extracting the full article content.

Designed for automation workflows, AI pipelines and integrations with platforms such as n8n.

---

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED)
![Pytest](https://img.shields.io/badge/Tests-Passing-success)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Table of Contents

- [Overview](#overview)
- [Why this project?](#Why-this-project)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Screenshots](#screenshots)
- [Architecture](#architecture)
- [Installation](#installation)
- [API Documentation](#api-documentation)
- [Authentication](#authentication)
- [Configuration](#configuration)
- [API Endpoints](#api-endpoints)
- [Request Example](#request-example)
- [Response Example](#response-example)
- [Health Endpoint](#health-endpoint)
- [Stats Endpoint](#stats-endpoint)
- [Running Tests](#running-tests)
- [Design Philosophy](#design-philosophy)
- [Roadmap](#roadmap)
- [Changelog](#changelog)
- [License](#license)

## Overview

News API is a lightweight REST API built with FastAPI that simplifies Google News integration.

Instead of dealing with Google redirect URLs and multiple extraction steps, a single endpoint provides structured news data in JSON format.

The API can:

- Search Google News by keyword.
- Resolve Google News redirect URLs.
- Extract the full article content (optional).
- Return normalized and structured JSON responses.
- Protect endpoints using an API Key.
- Provide built-in metrics and health monitoring.

The project was designed to be stateless, lightweight and easy to deploy using Docker.

## Why this project?

Google News provides an excellent source of news discovery, but the returned links are Google redirect URLs rather than the original publisher URLs.

News API solves this problem by exposing a single REST endpoint capable of searching, resolving and optionally extracting article content in a structured JSON format.

## Features

- 🔍 Search Google News
- 🔗 Resolve Google redirect URLs
- 📰 Optional article extraction
- 🔐 API Key authentication
- 📊 Built-in metrics endpoint
- ❤️ Health endpoint
- 📖 Swagger UI documentation
- 📚 ReDoc documentation
- 🐳 Docker support
- ✅ Automated tests with Pytest
- ⚡ FastAPI + Pydantic

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Pytest
- Google News

## Screenshots

### Swagger UI

![Swagger](assets/images/swagger.png)

---

### ReDoc

![ReDoc](assets/images/redoc.png)


## Architecture

```mermaid
flowchart LR

A[Client / n8n]

A --> B[News API]

B --> C[Google News]

C --> D[Resolve Google URLs]

D --> E[Extract Article]

E --> F[JSON Response]
```

The API follows a stateless architecture.

Each request is processed independently without storing any data.

All persistence, caching and post-processing are intentionally delegated to the client application (for example n8n workflows, databases or AI pipelines).

This keeps the API lightweight, horizontally scalable and easy to deploy.

## Installation

### Clone the repository
### Start the API

```bash
git clone https://github.com/SEU_USUARIO/news-api.git

cd news-api
```

Start the API

```bash
docker compose up --build
```

The API will be available at

```text
http://localhost:8000
```

## API Documentation

### Swagger UI

http://localhost:8000/docs

### ReDoc

http://localhost:8000/redoc


## Authentication

All protected endpoints require an API Key.

Send the key using the following HTTP header.

```text
X-API-Key: YOUR_API_KEY
```

## Configuration

| Variable | Required | Description | Default |
|-----------|:--------:|-------------|----------|
| API_KEY | ✅ | API authentication key | — |
| APP_NAME | ❌ | Application name | News API |
| APP_VERSION | ❌ | Application version | 1.0.0 |
| APP_DESCRIPTION | ❌ | API description | Search Google News, resolve article URLs and optionally extract article content. |
| ENVIRONMENT | ❌ | Runtime environment | development |


## API Endpoints

| Method | Endpoint | Description | Authentication |
|---------|----------|-------------|:--------------:|
| POST | `/buscar` | Search Google News articles | ✅ |
| GET | `/health` | Health check | ❌ |
| GET | `/stats` | Runtime metrics | ❌ |

## Request Example

```http
POST /buscar
```

```json
{
  "consulta": "Artificial Intelligence",
  "limite": 10,
  "idioma": "pt-BR",
  "pais": "BR",
  "resolver_urls": true,
  "extrair_conteudo": false
}
```

## Response Example

```json
[
  {
    "titulo": "...",
    "fonte": "...",
    "url": "...",
    "url_real": "...",
    "publicado_em": "...",
    "conteudo": "..."
  }
]
```

> **Note**
>
> Response shortened for readability.

## Health Endpoint

```http
GET /health
```

Example response

```json
{
  "status": "ok",
  "version": "1.0.0",
  "environment": "development",
  "uptime": "15m",
  "google_news": "online",
  "requests": 42,
  "tempo_medio_ms": 1840
}
```

## Stats Endpoint

```http
GET /stats
```

Example response

```json
{
  "requests": 42,
  "tempo_medio_ms": 1840
}
```

## Running Tests

```bash
pytest tests -v
```

Expected output:

```text
==============================

4 passed

==============================
```




## Design Philosophy

News API was intentionally designed to remain simple.

Instead of storing data, implementing caching or maintaining application state, the API focuses on one responsibility: retrieving and normalizing news data.

This makes the service lightweight, horizontally scalable and easy to integrate with automation platforms such as n8n, Make or custom AI pipelines.

Persistence, caching and orchestration are intentionally delegated to the client application.


## Roadmap

### Version 1.0.0

- ✅ Google News search
- ✅ Google URL resolver
- ✅ Optional article extraction
- ✅ API Key authentication
- ✅ Health endpoint
- ✅ Stats endpoint
- ✅ Swagger UI
- ✅ ReDoc
- ✅ Docker support
- ✅ Automated tests

### Future Roadmap

- ⬜ Redis cache
- ⬜ GitHub Actions (CI/CD)
- ⬜ Prometheus metrics
- ⬜ OpenTelemetry support
- ⬜ Rate limiting
- ⬜ Multi-language documentation

## Changelog

### v1.0.0

Initial public release.

Main features:

- Google News search
- URL resolution
- Optional article extraction
- API Key authentication
- Docker support
- Swagger & ReDoc documentation
- Health and metrics endpoints
- Automated tests

For the complete history, see the [CHANGELOG](CHANGELOG.md).


## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

---

Built with FastAPI, Python and Docker.

Designed for automation.
# Enterprise ML Platform

A production-style AI/ML platform learning project

## Goals

- Build an AI/ML inference API using FastAPI
- Containerize applications using Docker
- Deploy applications using AWS ECS and Fargate
- Provision infrastructure using Terraform and OpenTofu
- Automate CI/CD using GitHub Actions
- Implement model lifecycle management using SageMaker
- Integrate Amazon Bedrock for generative AI
- Monitor applications using CloudWatch
- Build dashboards using Prometheus and Grafana

## Current Status

- [x] Python project initialization
- [x] Configuration management
- [x] Health check implementation
- [x] Automated unit tests
- [x] GitHub Actions CI configuration
- [x] FastAPI application implementation
- [ ] Docker containerization
- [ ] AWS deployment
- [ ] Infrastructure as Code
- [ ] Continuous deployment
- [ ] SageMaker model pipeline
- [ ] Observability
- [ ] Production troubleshooting

## Local Setup

Requires Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run Application

```bash
python -m uvicorn app.main:app --reload
```

## API Endpoints

| Endpoint | Description |
|---|---|
| GET / | Application information |
| GET /health | Application health |
| GET /docs | Interactive API documentation |

## Run Tests

```bash
python -m pytest -v
```

## Code Quality

```bash
ruff check .
ruff format --check .
```

## Architecture

To be added as the project develops

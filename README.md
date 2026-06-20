# DevOps Pipeline Demo

![CI/CD](https://github.com/hkstew/devops-pipeline-demo/actions/workflows/ci-cd.yml/badge.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue?logo=docker)
![Python](https://img.shields.io/badge/python-3.12-blue?logo=python)

A small Flask **To-Do List API** wrapped in a complete, production-style DevOps
pipeline. The application itself is intentionally simple — the goal of this
repo is to demonstrate the **tooling and workflow** around an application:
containerization, automated testing, CI/CD, and reverse-proxy deployment.

## Why this project exists

This is a portfolio project built to demonstrate practical DevOps skills:
writing a `Dockerfile` correctly (multi-stage thinking, non-root user,
health checks), wiring up CI/CD with GitHub Actions, and running multi-container
apps with `docker-compose`.

## Architecture

```mermaid
flowchart LR
    Dev["Developer"] -->|git push| GH["GitHub Repo"]
    GH --> CI["GitHub Actions"]
    CI -->|1. Run tests pytest| Test["Unit Tests"]
    CI -->|2. Lint flake8| Lint["Code Lint"]
    CI -->|3. Build image| Build["Docker Build"]
    Build -->|4. Push| Hub["Docker Hub Registry"]
    Hub -->|docker compose pull & up| Server["Deployment Target<br/>(VM / Server)"]

    subgraph Runtime["Running Containers"]
        Nginx["Nginx Reverse Proxy<br/>:8080"] --> App["Flask App<br/>:5000"]
    end

    Server --> Runtime
```

## Tech Stack

| Layer            | Tool                  |
|------------------|------------------------|
| Application      | Flask (Python 3.12)   |
| Containerization | Docker, docker-compose|
| Reverse Proxy    | Nginx                 |
| CI/CD            | GitHub Actions         |
| Testing          | pytest                |
| Linting          | flake8                |
| Registry         | Docker Hub             |

## Project Structure

```
devops-pipeline-demo/
├── app/
│   ├── app.py              # Flask application
│   └── requirements.txt
├── tests/
│   └── test_app.py         # pytest unit tests
├── nginx/
│   └── default.conf        # reverse proxy config
├── .github/workflows/
│   └── ci-cd.yml           # CI/CD pipeline definition
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Running locally

### Option 1 — Docker Compose (recommended)
```bash
docker compose up --build
# App available at http://localhost:8080 (via Nginx)
```

### Option 2 — Plain Docker
```bash
docker build -t devops-pipeline-demo .
docker run -p 5000:5000 devops-pipeline-demo
```

### Option 3 — Run directly with Python
```bash
cd app
pip install -r requirements.txt
python app.py
# App available at http://localhost:5000
```

## Running tests
```bash
pip install pytest
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint        | Description           |
|--------|-----------------|------------------------|
| GET    | `/health`       | Health check           |
| GET    | `/todos`        | List all todos         |
| POST   | `/todos`        | Create a todo          |
| PUT    | `/todos/<id>`   | Update a todo          |
| DELETE | `/todos/<id>`   | Delete a todo          |

Example:
```bash
curl -X POST http://localhost:8080/todos -H "Content-Type: application/json" -d '{"task": "Deploy to prod"}'
```

## CI/CD Pipeline

Every push to `main` triggers:
1. **Test** — runs the pytest suite
2. **Lint** — checks code style with flake8
3. **Build & Push** — builds the Docker image and pushes it to Docker Hub
   (tagged with both `latest` and the commit SHA)

> To enable the push step on your own fork, add `DOCKERHUB_USERNAME` and
> `DOCKERHUB_TOKEN` as repository secrets under
> **Settings → Secrets and variables → Actions**.

## What this project demonstrates

- Writing a clean, secure `Dockerfile` (non-root user, slim base image, health check)
- Multi-container orchestration with `docker-compose`
- Reverse proxy configuration with Nginx
- A working CI/CD pipeline with test → lint → build → push stages
- Basic automated testing practices

## Possible next steps

- Add Terraform to provision the deployment target on AWS/GCP
- Add Prometheus + Grafana for monitoring
- Add a persistent database (PostgreSQL) instead of in-memory storage
- Deploy automatically to a server via SSH or to a Kubernetes cluster

## Author

Built by Hattakorn Sawaengkarn as a portfolio project while job-hunting for a
DevOps Engineer role. Feedback welcome!

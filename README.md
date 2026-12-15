# DevOps Capstone Project - Customer Accounts Microservice

![Build Status](https://github.com/cuacaniuthung/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg)

## Overview

This repository contains the **Customer Accounts Microservice** for the IBM DevOps and Software Engineering Capstone Project. It provides a RESTful API built with Flask and SQLAlchemy to manage customer accounts (`CREATE`, `LIST`, `READ`, `UPDATE`, `DELETE`), secured with `Flask-Talisman` and `Flask-Cors`, tested with automated unit tests and linting, containerized with Docker, and deployed to Kubernetes via a Tekton CD pipeline.

## Project Structure

- `service/`: Flask microservice application (`models.py`, `routes.py`, `config.py`, `__init__.py`, `common/`)
- `tests/`: Automated unit and integration tests (`test_models.py`, `test_routes.py`, `factories.py`)
- `.github/workflows/ci-build.yaml`: GitHub Actions CI workflow (checkout, dependencies, lint, unit tests)
- `Dockerfile`: Container image definition running Gunicorn on port `8080`
- `deploy/`: Kubernetes manifests (`deployment.yaml`, `service.yaml`)
- `tekton/`: Tekton CD pipeline manifests (`tasks.yaml`, `pipeline.yaml`, `pipelinerun.yaml`)
- `setup.cfg`: Configuration for `nosetests`, `coverage`, `flake8`, and `pylint`
- `user-story.md`: Agile user story template

## API Endpoints

| Operation | Method | Endpoint |
| :--- | :--- | :--- |
| Service Info | `GET` | `/` |
| Health Check | `GET` | `/health` |
| Create Account | `POST` | `/accounts` |
| List Accounts | `GET` | `/accounts` |
| Read Account | `GET` | `/accounts/<id>` |
| Update Account | `PUT` | `/accounts/<id>` |
| Delete Account | `DELETE` | `/accounts/<id>` |

## Running Locally

```bash
pip install -r requirements.txt
nosetests
flake8 service tests
flask run --host=0.0.0.0 --port=8080
```

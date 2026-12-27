```mermaid
graph TD
A[Hello] --> B[Mermaid Test]
```

# 🚀 Production GitOps Platform

A production-style GitOps platform built using **Docker**, **Kubernetes (Kind)**, **Helm**, **ArgoCD**, and **GitHub Actions**.

The project demonstrates how modern DevOps teams automate application deployment using the GitOps approach, where Git acts as the single source of truth. Any change pushed to GitHub is automatically synchronized to Kubernetes through ArgoCD.

---

## 📌 Project Overview

This project includes:

- Dockerized Flask application
- Kubernetes deployment on Kind
- Helm chart for reusable deployments
- GitHub Actions CI pipeline
- ArgoCD continuous deployment (GitOps)
- Automatic synchronization from GitHub to Kubernetes
- Replica scaling through Git commits
---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Containerization | Docker |
| Container Orchestration | Kubernetes (Kind) |
| Package Management | Helm |
| GitOps | ArgoCD |
| CI | GitHub Actions |
| Version Control | Git & GitHub |
| Operating System | Windows 11 |
---

## ✨ Features

- Dockerized Flask application
- Kubernetes deployment using Kind
- Helm chart for reusable application deployment
- GitHub Actions CI pipeline
- ArgoCD GitOps deployment
- Automatic synchronization between GitHub and Kubernetes
- Self-healing deployment with ArgoCD
- Replica scaling through Git commits
---

## 📂 Project Structure

```text
production-gitops-platform/
│
├── app/                  # Flask application
├── helm/
│   └── gitops-demo/      # Helm chart
├── argocd/               # ArgoCD Application
├── monitoring/           # Monitoring configuration
├── github-actions/       # CI related files
├── manifests/            # Initial Kubernetes manifests
├── docs/                 # Documentation
└── README.md
---


```
## 🏗️ Architecture Diagram

```mermaid
flowchart TD
    A[Developer] -->|Git Push| B[GitHub Repository]
    B --> C[GitHub Actions CI]
    C -->|Build & Validate| D[Docker Image]
    B --> E[ArgoCD]
    E -->|Sync Helm Chart| F[Helm]
    F --> G[Kubernetes Cluster - Kind]
    G --> H[Flask Application Pods]
    H --> I[Service - NodePort]
    G --> J[Prometheus & Grafana Monitoring]
```
---

## 🔄 GitOps Workflow

1. Developer pushes application or configuration changes to GitHub.

2. GitHub Actions runs the CI pipeline:
   - Checks out the source code
   - Installs application dependencies
   - Validates Python code
   - Builds the Docker image

3. ArgoCD continuously monitors the GitHub repository.

4. When changes are detected:
   - ArgoCD pulls the latest Helm chart configuration
   - Synchronizes the desired state with Kubernetes
   - Updates application resources automatically

5. Kubernetes manages application availability using Deployments and Pods.

---

## ☸️ Kubernetes Deployment

The application is deployed on a local Kubernetes cluster using Kind.

Kubernetes resources:

- Deployment
  - Manages application replicas
  - Ensures pods remain available

- Service
  - Exposes the application using NodePort

- Helm Chart
  - Packages Kubernetes manifests
  - Provides reusable deployment configuration

---

## 📸 Project Screenshots

### GitHub Actions CI Pipeline

GitHub Actions automatically validates the application and builds the Docker image after code changes.

![GitHub Actions CI](docs/screenshots/github-actions-ci.png)


### ArgoCD GitOps Dashboard

ArgoCD monitors the Git repository and synchronizes the application state with Kubernetes.

![ArgoCD Dashboard](docs/screenshots/argocd-dashboard.png)


### Kubernetes Deployment

Application pods running successfully inside the Kubernetes cluster.

![Kubernetes Pods](docs/screenshots/kubernetes-pods.png)


### Helm Deployment

Helm release managing the Kubernetes application deployment.

![Helm Release](docs/screenshots/helm-release.png)


### GitHub Repository Structure

Project organization containing application code, Helm charts, ArgoCD configuration, and CI workflow.

![Repository Structure](docs/screenshots/github-structure.png)
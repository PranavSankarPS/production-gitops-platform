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

The outer ` ```` ` is preventing GitHub from rendering Mermaid.

---

## Fix it

Open `README.md`.

Replace the entire diagram section with exactly this:

````markdown
---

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
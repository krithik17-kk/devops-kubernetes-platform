# DevOps Kubernetes Platform

A hands-on DevOps project demonstrating containerization, Kubernetes orchestration, automated CI/CD, autoscaling, monitoring, and HTTPS traffic management.

## Architecture

```mermaid
flowchart TD
    A[Developer Push] --> B[GitHub Actions]
    B --> C[Build Docker Image]
    C --> D[GitHub Container Registry]
    D --> E[Self-hosted Windows Runner]
    E --> F[Kind Kubernetes Cluster]
    F --> G[DevOps Demo Application]
    G --> H[Traefik Gateway API]
    H --> I[HTTP to HTTPS]
    F --> J[Prometheus]
    J --> K[Grafana]
    F --> L[Horizontal Pod Autoscaler]
```

## Technology Stack

| Area | Technologies |
|---|---|
| Containerization | Docker |
| Orchestration | Kubernetes, Kind |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Infrastructure | Kubernetes YAML |
| Gateway | Traefik, Gateway API |
| Monitoring | Prometheus, Grafana |
| Autoscaling | Kubernetes HPA |
| Storage | Kubernetes PVC |
| Application | Python |
| Operating Environment | Windows, PowerShell |

## Implemented Features

- Dockerized Python application.
- Kubernetes Deployment with two replicas.
- Kubernetes Service for application access.
- Liveness and readiness health probes.
- CPU and memory resource requests and limits.
- Horizontal Pod Autoscaler (2–5 replicas).
- Rolling updates and rollback testing.
- GitHub Actions CI/CD pipeline.
- Automated Docker image build and push to GHCR.
- Deployment through a self-hosted Windows runner.
- Prometheus metrics collection.
- Grafana dashboards for application and cluster monitoring.
- Grafana CPU and memory alert rules.
- Persistent storage for Prometheus.
- Traefik Gateway API routing.
- HTTPS termination using a Kubernetes TLS secret.
- HTTP-to-HTTPS redirection.

## CI/CD Workflow

1. Developer pushes code to the `master` branch.
2. GitHub Actions checks out the source.
3. Docker Buildx builds the application image.
4. The image is pushed to GitHub Container Registry.
5. The self-hosted Windows runner pulls the new image.
6. The image is loaded into the Kind cluster.
7. Kubernetes Deployment is updated.
8. Rollout status is verified.

## Repository Structure

```text
devops-kubernetes-platform/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app.py
├── Dockerfile
├── requirements.txt
├── deployment.yaml
├── service.yaml
├── gateway.yaml
├── devops-route.yaml
├── http-redirect.yaml
└── README.md
```

## Run Locally

Prerequisites:
- Docker Desktop
- Kind
- kubectl
- Helm
- AWS CLI is not required for the local deployment.

Create the local Kubernetes cluster:

```powershell
kind create cluster --name devops-lab
```

Deploy the application:

```powershell
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

Check deployment:

```powershell
kubectl get pods
kubectl get deployments
kubectl get services
```

Check application health:

```powershell
kubectl port-forward service/devops-demo 8000:8000
```

Open `http://localhost:8000/health`.

## Monitoring

The project uses the Prometheus Community kube-prometheus-stack Helm chart.

Components:
- Prometheus for metrics collection.
- Grafana for dashboards and visualization.
- Alert rules for application CPU and memory.
- Persistent volume claim for Prometheus data.

Check monitoring:

```powershell
kubectl get pods -n monitoring
kubectl get pvc -n monitoring
```

## Gateway and HTTPS

Traefik provides Gateway API routing and HTTPS termination.

The local hostname used is:

`devops.local`

The TLS certificate is self-signed and intended for local lab testing.

## Verification

The project has been tested for:
- Application deployment and health.
- Kubernetes pod availability.
- Rolling updates and rollback.
- CI/CD image build and deployment.
- HPA configuration and metrics.
- Prometheus and Grafana monitoring.
- Grafana alert rule evaluation.
- Gateway API route configuration.
- HTTPS configuration.

## Project Scope and Limitations

- Current deployment runs on a local Kind Kubernetes cluster.
- AWS EKS deployment has not been performed.
- Local TLS uses a self-signed certificate.
- Prometheus storage uses the local cluster storage provisioner.
- The self-hosted CI/CD runner requires the local cluster to be available.

This project demonstrates practical DevOps workflows in a local Kubernetes environment and provides a foundation for a future cloud deployment.

## Author

**Krithik Kotian**

GitHub: https://github.com/krithik17-kk

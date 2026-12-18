# Secure CI/CD Pipeline with Kubernetes Deployment

A small Flask app with a GitHub Actions pipeline that scans for security issues on every push and then deploys the app to a Kubernetes cluster.

## Pipeline flow

Code push -> security scans -> Docker build -> deploy to Kubernetes -> smoke test

## Job 1: security-pipeline

| Step | Tool | What it checks |
|------|------|----------------|
| Static code scan | Bandit | Insecure Python code patterns |
| Build | Docker | Builds the container image |
| Image scan | Trivy | CRITICAL and HIGH vulnerabilities in the image |
| Secret scan | Trivy | Hardcoded secrets in the repo |

The pipeline fails if a fixable CRITICAL or HIGH vulnerability or a secret is found.

## Job 2: deploy-kubernetes

Runs only if Job 1 passes.

| Step | What happens |
|------|--------------|
| Create cluster | A temporary Kubernetes cluster is created with kind |
| Deploy | Manifests in the k8s folder are applied (Deployment with 2 replicas and a Service) |
| Rollout check | Waits until all pods are ready |
| Smoke test | Calls the /health endpoint through the Service |

## Security and reliability practices

- Container runs as a non-root user
- Slim base image, OS packages patched during build
- Pinned dependency versions
- Workflow runs with read-only token permissions
- Kubernetes: no privilege escalation, all Linux capabilities dropped, CPU and memory limits, readiness and liveness probes, rolling updates with zero unavailable pods

## Run locally

Without Docker:

```
cd app
pip install -r requirements.txt
python app.py
```

With Docker:

```
docker build -t secure-cicd-app .
docker run -p 8080:8080 secure-cicd-app
```

Open http://127.0.0.1:8080 and http://127.0.0.1:8080/health

## Next steps

- Add SonarQube code quality scan
- Provision cloud infrastructure with Terraform
- Add Prometheus and Grafana monitoring

# Secure CI/CD Pipeline

A small Flask app with a GitHub Actions pipeline that checks security on every push and pull request.

## Pipeline steps

| Step | Tool | What it checks |
|------|------|----------------|
| Static code scan | Bandit | Insecure Python code patterns |
| Build | Docker | Builds the container image |
| Image scan | Trivy | CRITICAL and HIGH vulnerabilities in the image |
| Secret scan | Trivy | Hardcoded secrets in the repo |

The pipeline fails if a fixable CRITICAL or HIGH vulnerability or a secret is found.

## Security practices used

- Container runs as a non-root user
- Slim base image to reduce attack surface
- Pinned dependency versions
- Workflow runs with read-only token permissions

## Run locally

```
docker build -t secure-cicd-app .
docker run -p 8080:8080 secure-cicd-app
```

Open http://localhost:8080 and http://localhost:8080/health

## Next steps

- Add SonarQube code quality scan
- Deploy to Kubernetes with Terraform

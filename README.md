# AccuKnox DevOps Trainee Assessment – Wisecow on Kubernetes

This repository contains the Wisecow containerization, Kubernetes deployment, CI/CD workflow, TLS ingress configuration, and the two scripting exercises for the AccuKnox practical assessment.

## Assessment scope

1. Containerize the upstream [Wisecow application](https://github.com/nyrahul/wisecow).
2. Deploy it to Kubernetes and expose it through a Kubernetes Service.
3. Build and publish Docker images automatically with GitHub Actions.
4. Deploy the commit-specific image to Kubernetes through a self-hosted GitHub Actions runner.
5. Configure TLS for the application through Kubernetes Ingress.
6. Implement a Bash system health monitor and a Python application health checker.

## Repository layout

```text
.
├── Dockerfile
├── .dockerignore
├── server.py
├── wisecow.sh
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── ingress.yaml
│   └── tls-secret.example.yaml
├── .github/workflows/
│   └── ci-cd.yaml
└── scripts/
    ├── system_monitor.sh
    └── app_health_checker.py
```

## Verified implementation status

- [x] Docker image builds and the container serves the Wisecow page.
- [x] Kubernetes Deployment runs two healthy replicas.
- [x] Kubernetes NodePort Service exposes the application.
- [x] GitHub Actions builds and publishes Docker images to Docker Hub.
- [x] Bash system health monitor executed successfully.
- [x] Python application health checker returned HTTP 200 from the Kubernetes Service.
- [x] Ingress TLS/HTTPS tested locally using port-forwarding and a self-signed certificate.
- [x] Fresh end-to-end GitHub Actions run confirming automatic Kubernetes deployment (run #15: https://github.com/Divakar042/accuknox-wisecow-k8s/actions/runs/52109507845).
- [ ] Capture final evidence screenshots and complete the assessment walkthrough.

## 1. Run the application locally

```bash
docker build -t wisecow:local .
docker run --rm -p 4499:4499 wisecow:local
```

Open http://localhost:4499.

## 2. Kubernetes deployment

The manifests are in `k8s/` and use the `wisecow` namespace.

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods,svc -n wisecow
```

The Service uses NodePort for local Minikube access. You can also use:

```bash
minikube service wisecow -n wisecow
```

## 3. GitHub Actions CI/CD

The workflow `.github/workflows/ci-cd.yaml` builds and pushes both `latest` and commit-SHA Docker tags to Docker Hub on pushes to `main`. It then runs the Kubernetes deployment job on a self-hosted runner with labels `self-hosted, linux, x64`.

Configure these repository Actions secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

The self-hosted runner must have `kubectl` configured for the target Minikube cluster. Since this is a local cluster, the WSL environment, Docker Desktop, and Minikube must be running for deployment jobs to succeed.

The deployment job updates the `wisecow` Deployment to the image tagged with the exact commit SHA and waits for the rollout to complete.

## 4. TLS / HTTPS

The Ingress uses a TLS secret named `wisecow-tls`. Do not commit private keys or real certificates.

For local lab testing, create a self-signed certificate and secret:

```bash
mkdir -p local-tls
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout local-tls/tls.key -out local-tls/tls.crt \
  -subj "/CN=wisecow.local/O=Wisecow"
kubectl create secret tls wisecow-tls \
  --cert=local-tls/tls.crt --key=local-tls/tls.key \
  -n wisecow
```

HTTPS was verified locally through an Ingress-controller port-forward. Direct access through the local hostname may depend on the host/WSL networking configuration. The self-signed certificate is for lab verification only; use a trusted certificate for a public deployment.

## 5. Scripting exercises

### Linux system health monitor

```bash
chmod +x scripts/system_monitor.sh
./scripts/system_monitor.sh
```

The script reports system uptime, CPU load, memory, disk usage, and top processes, with a root-filesystem usage warning threshold.

### Python application health checker

```bash
python3 scripts/app_health_checker.py http://localhost:4499
```

For Kubernetes Service testing, forward the Service to localhost in another terminal:

```bash
kubectl port-forward -n wisecow svc/wisecow 18080:80
python3 scripts/app_health_checker.py http://localhost:18080
```

The checker returns exit code 0 for a successful HTTP response and 1 when the endpoint is unhealthy or unreachable.

## Security notes

- Never commit Docker Hub tokens, kubeconfig files, TLS private keys, or other credentials.
- Store registry credentials as GitHub Actions secrets.
- Keep generated certificates and local test artifacts out of Git.

## Upstream application

Wisecow source: https://github.com/nyrahul/wisecow

This repository contains deployment and assessment work around the upstream application. Consult the upstream license before redistribution.

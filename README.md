# AccuKnox DevOps Trainee Assessment – Wisecow on Kubernetes

This repository contains the implementation workspace for the AccuKnox practical assessment.

## Assessment scope

1. Containerize the upstream [Wisecow application](https://github.com/nyrahul/wisecow).
2. Deploy it to Kubernetes and expose it through a Kubernetes Service.
3. Build and publish a Docker image automatically with GitHub Actions.
4. Configure TLS for the application through Kubernetes Ingress.
5. Implement two scripting exercises:
   - Linux system health monitor (Bash)
   - Application health checker (Python)

## Repository layout

```text
.
├── Dockerfile
├── .dockerignore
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

## Current implementation status

- [x] Initial project structure and starter configuration
- [x] Docker build definition
- [x] Kubernetes Deployment, Service and Ingress templates
- [x] GitHub Actions image build/publish workflow
- [x] Bash system monitor
- [x] Python application health checker
- [ ] Local Docker build and runtime verification
- [ ] Kubernetes deployment verification
- [ ] GitHub Actions run verification
- [ ] TLS certificate and HTTPS verification
- [ ] Final screenshots and assessment walkthrough

> The files are starter implementation and have not yet been validated in a running Docker/Kubernetes environment. Status will be updated only after tests pass.

## 1. Build and run locally

Install Docker, then run:

```bash
docker build -t wisecow:local .
docker run --rm -p 4499:4499 wisecow:local
```

Open `http://localhost:4499`.

## 2. Kubernetes

The manifests are in `k8s/`. They use the namespace `wisecow`.

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods,svc -n wisecow
```

The Service is NodePort for simple local Minikube access. After deployment, use:

```bash
minikube service wisecow -n wisecow
```

For TLS, install an Ingress controller and create the TLS secret described below before applying `k8s/ingress.yaml`.

## 3. GitHub Actions – image publishing

The workflow `.github/workflows/ci-cd.yaml` builds and pushes the image to Docker Hub when code is pushed to `main`.

Configure these repository secrets in **Settings → Secrets and variables → Actions → Secrets**:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

The workflow publishes `latest` and a short commit-SHA tag.

### Optional Kubernetes continuous deployment

The workflow includes an optional deployment job that runs only when a self-hosted GitHub Actions runner is configured with labels `self-hosted, linux, x64`. The runner must have `kubectl` installed and access to the target cluster. A GitHub-hosted runner cannot directly reach a laptop's local Minikube cluster.

Enable/configure the runner only after the Kubernetes cluster is ready. The job updates the Deployment image to the exact commit-SHA image.

## 4. TLS / HTTPS

The Ingress expects a TLS secret named `wisecow-tls`. Do **not** commit private keys or real certificates.

For local testing, create a self-signed certificate and secret locally:

```bash
mkdir -p local-tls
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout local-tls/tls.key -out local-tls/tls.crt \
  -subj "/CN=wisecow.local/O=Wisecow"
kubectl create namespace wisecow --dry-run=client -o yaml | kubectl apply -f -
kubectl create secret tls wisecow-tls \
  --cert=local-tls/tls.crt --key=local-tls/tls.key \
  -n wisecow
```

Add `wisecow.local` to your local hosts file pointing to the Ingress IP, then test HTTPS. A self-signed certificate is for lab verification only; use a trusted certificate (for example, cert-manager with Let's Encrypt) for a public deployment.

## 5. Scripting exercises

### Linux system monitor

```bash
chmod +x scripts/system_monitor.sh
./scripts/system_monitor.sh
```

### Application health checker

```bash
python3 scripts/app_health_checker.py http://localhost:4499
```

The checker returns exit code 0 for a successful HTTP response and 1 for a failed check.

## Security notes

- Never commit Docker Hub tokens, kubeconfig files, TLS private keys, or other credentials.
- Use GitHub Actions secrets for registry credentials.
- Keep generated certificates and local test artifacts out of Git.

## Upstream application

Wisecow source: https://github.com/nyrahul/wisecow

The upstream project is maintained by its original author. This repository contains deployment and assessment work around that application; consult the upstream license before redistribution.

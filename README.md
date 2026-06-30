# Kimchi & Co. - Docker & Kubernetes Deployment

A Django app containerized with Docker and deployed locally on Kubernetes via Minikube. This repo focuses on the containerization and orchestration setup rather than the application itself.

## Docker

- `Dockerfile` builds the app image
- `docker-compose.yml` for local development
- `docker-entrypoint.sh` handles migrations, static file collection, and database seeding on container start

## Kubernetes

Manifests live in `kfood/k8s/`:

| File | Purpose |
|---|---|
| `pod.yml` | Standalone Pod for the app container |
| `deployment.yml` | Deployment managing 2 replicas |
| `service.yml` | NodePort Service exposing the app on port 30080 |

### Deploying to Minikube

```bash
minikube start

docker build -t kimchi-co:latest .
minikube image load kimchi-co:latest

kubectl apply -f kfood/k8s/

kubectl get pods
kubectl get deployments
kubectl get services

minikube service kfood-service --url
```

### Notes

- Minikube runs its own Docker daemon, separate from the host. Locally built images must be loaded in with `minikube image load`.
- Images tagged `:latest` default `imagePullPolicy` to `Always`, which forces a registry pull even if the image is already loaded locally. Set `imagePullPolicy: IfNotPresent` to avoid `ImagePullBackOff`.
- `containerPort` / `targetPort` in the manifests must match the port the app server actually listens on inside the container, or the Service won't reach a running pod.

## Stack

Django, Gunicorn, Docker, Kubernetes (Minikube)

## Structure

```
.
├── Dockerfile
├── docker-compose.yml
├── docker-entrypoint.sh
├── manage.py
├── requirements.txt
├── food/
├── kfood/
│   └── k8s/
│       ├── pod.yml
│       ├── deployment.yml
│       └── service.yml
```

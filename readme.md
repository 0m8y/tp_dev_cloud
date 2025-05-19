# Déploiement Kubernetes : FastAPI + MySQL + HPA

## 1. Préparation de l'environnement

### 1.1 Dépendances système

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install curl wget git unzip -y
```

### 1.2 Docker (via Docker Desktop pour Windows)

* Docker Desktop doit être installé et activé pour WSL2 sur Windows
* Dans WSL :

```bash
sudo usermod -aG docker $USER
newgrp docker
```

### 1.3 Minikube

```bash
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube
```

### 1.4 kubectl

```bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/
```

---

## 2. Démarrer le cluster

### Lancer Minikube avec Docker

```bash
minikube start --driver=docker
kubectl config use-context minikube
```

### Vérification

```bash
kubectl get nodes
```

---

## 3. Installer le Metrics Server (pour le HPA)

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml

kubectl patch deployment metrics-server -n kube-system \
  --type='json' \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
```

---

## 4. Déploiement des composants

### 4.1 Base de données MySQL

```bash
kubectl apply -f database/mysql-pv.yaml
kubectl apply -f database/mysql-pvc.yaml
kubectl apply -f configmap.yaml
kubectl apply -f database/mysql-deployment.yaml
```

### 4.2 Injecter le script SQL dans MySQL

```bash
kubectl get pods                          # récupérer le nom du pod mysql
kubectl cp database/init.sql <mysql-pod>:/init.sql
kubectl exec -it <mysql-pod> -- sh -c "mysql -u root -ppassword instrumentsdb < /init.sql"
kubectl exec -it <mysql-pod> -- mysql -u root -ppassword -e "USE instrumentsdb; SELECT COUNT(*) FROM instruments;"
```

---

## 5. Déploiement de l'application FastAPI

### 5.1 Construire l'image Docker

```bash
eval $(minikube docker-env)
docker build -t poc-fastapi:latest -f Dockerfile .
```

### 5.2 Déployer l'application

```bash
kubectl apply -f k8s/app/deployment.yaml
kubectl apply -f k8s/app/service.yaml
```

---

## 6. Autoscaling avec HPA

```bash
kubectl apply -f k8s/app/hpa.yaml
```

---

## 7. Vérification

### Lister les pods

```bash
kubectl get pods
```

### Vérifier l’utilisation CPU

```bash
kubectl top pods
```

### Forcer la charge CPU

```bash
curl http://<minikube-ip>:<nodeport>/cpu-load
```

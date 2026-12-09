# Docker Interview Questions & Answers
## Simple English + Hinglish + Code Snippets

> **For Freshers and Junior Developers — FastAPI / AI / ML focused**

---

# Table of Contents

1. [Docker Basics](#1-docker-basics)
2. [Docker Images and Containers](#2-docker-images-and-containers)
3. [Dockerfile](#3-dockerfile)
4. [Docker Commands](#4-docker-commands)
5. [Docker Networking](#5-docker-networking)
6. [Docker Volumes](#6-docker-volumes)
7. [Docker Compose](#7-docker-compose)
8. [Docker and FastAPI](#8-docker-and-fastapi)
9. [Docker Security](#9-docker-security)
10. [Docker in Production](#10-docker-in-production)
11. [Scenario-Based Questions](#11-scenario-based-questions)
12. [Advanced Docker Questions](#12-advanced-docker-questions)
13. [Quick Revision](#13-quick-revision)

---

# 1. Docker Basics

## Q1. What is Docker?

### Simple English

Docker is a platform used to package, ship, and run applications in isolated environments called containers.

### Hinglish

Docker ek platform hai jo application, dependencies, libraries aur configuration ko package karke container ke andar run karta hai.

### Interview Answer

> Docker is a containerization platform that packages an application and its dependencies into a standardized unit called a container.

---

## Q2. Why do we use Docker?

Docker is mainly used for:

- Consistent environments
- Easy deployment
- Dependency isolation
- Portability
- Fast application startup
- Scalability
- CI/CD
- Microservices

### Example

Without Docker:

```text
Developer Machine
Python 3.12
FastAPI version X
Pandas version Y
        ↓
"It works on my machine!"
```

With Docker:

```text
Docker Image
    ↓
Container
    ↓
Same environment everywhere
```

---

## Q3. What is containerization?

Containerization is the process of packaging an application with its dependencies into a container.

### Hinglish

Containerization ka matlab hai application + dependencies ko ek isolated container mein package karna.

---

## Q4. What is a Docker container?

A container is a running instance of a Docker image.

### Interview Answer

> A Docker container is a lightweight, isolated environment in which an application and its dependencies run.

---

## Q5. What is a Docker image?

A Docker image is a read-only template used to create containers.

Example:

```bash
docker pull python:3.12
```

Here:

```text
python:3.12 → Docker Image
```

---

## Q6. Difference between Docker image and container?

| Image | Container |
|---|---|
| Blueprint/template | Running instance |
| Read-only | Runtime environment |
| Used to create containers | Created from image |
| Can be stored in registry | Can be started/stopped |

### Easy Example

```text
Image
  ↓
Container 1
Container 2
Container 3
```

One image can create multiple containers.

---

## Q7. What is Docker Engine?

Docker Engine is the core technology that builds and runs Docker containers.

It includes:

- Docker CLI
- Docker daemon
- Docker APIs

---

## Q8. What is Docker Daemon?

Docker daemon (`dockerd`) is a background process responsible for managing:

- Images
- Containers
- Networks
- Volumes

---

## Q9. What is Docker CLI?

Docker CLI is the command-line interface used to communicate with Docker.

Example:

```bash
docker ps
docker images
docker build
docker run
```

---

## Q10. What is Docker Hub?

Docker Hub is a public container registry where Docker images can be stored and downloaded.

Example:

```bash
docker pull python:3.12
```

---

# 2. Docker Images and Containers

## Q11. What happens when you run `docker run`?

Example:

```bash
docker run nginx
```

Docker generally:

1. Checks whether the image exists locally.
2. Pulls it if required.
3. Creates a container.
4. Starts the container.

Flow:

```text
docker run
     ↓
Check Image
     ↓
Pull Image if needed
     ↓
Create Container
     ↓
Start Container
```

---

## Q12. What is the difference between `docker run` and `docker start`?

### `docker run`

Creates a new container and starts it.

```bash
docker run nginx
```

### `docker start`

Starts an existing stopped container.

```bash
docker start my-container
```

---

## Q13. Difference between `docker create` and `docker run`?

```bash
docker create nginx
```

Creates the container but does not start it.

```bash
docker run nginx
```

Creates and starts the container.

---

## Q14. How do you list running containers?

```bash
docker ps
```

All containers:

```bash
docker ps -a
```

---

## Q15. How do you stop a container?

```bash
docker stop <container_id>
```

Example:

```bash
docker stop my-api
```

---

## Q16. How do you remove a container?

```bash
docker rm <container_id>
```

Force removal:

```bash
docker rm -f <container_id>
```

---

## Q17. How do you see Docker images?

```bash
docker images
```

Modern equivalent:

```bash
docker image ls
```

---

## Q18. How do you remove a Docker image?

```bash
docker rmi <image_id>
```

---

## Q19. How do you see container logs?

```bash
docker logs <container_id>
```

Follow logs:

```bash
docker logs -f <container_id>
```

---

## Q20. How do you enter a running container?

```bash
docker exec -it <container_id> bash
```

For Alpine images:

```bash
docker exec -it <container_id> sh
```

---

# 3. Dockerfile

## Q21. What is a Dockerfile?

A Dockerfile is a text file containing instructions used to build a Docker image.

Example:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

---

## Q22. What is `FROM` in Dockerfile?

`FROM` specifies the base image.

```dockerfile
FROM python:3.12-slim
```

This means our image starts from Python 3.12 slim.

---

## Q23. What is `WORKDIR`?

`WORKDIR` sets the working directory inside the container.

```dockerfile
WORKDIR /app
```

After this, commands execute relative to `/app`.

---

## Q24. What is `COPY`?

`COPY` copies files from the build context into the image.

```dockerfile
COPY requirements.txt .
COPY . .
```

---

## Q25. What is `RUN`?

`RUN` executes a command while building the image.

```dockerfile
RUN pip install -r requirements.txt
```

---

## Q26. What is `CMD`?

`CMD` specifies the default command executed when the container starts.

```dockerfile
CMD ["python", "app.py"]
```

---

## Q27. Difference between CMD and RUN?

| RUN | CMD |
|---|---|
| Executes during image build | Executes when container starts |
| Creates image layer | Defines default runtime command |
| Example: install packages | Example: start application |

Example:

```dockerfile
RUN pip install fastapi
CMD ["python", "app.py"]
```

---

## Q28. What is `ENTRYPOINT`?

`ENTRYPOINT` defines the main executable for the container.

Example:

```dockerfile
ENTRYPOINT ["python"]
CMD ["app.py"]
```

Container effectively runs:

```bash
python app.py
```

---

## Q29. Difference between CMD and ENTRYPOINT?

### CMD

Can easily be overridden.

```dockerfile
CMD ["python", "app.py"]
```

### ENTRYPOINT

Defines the main executable.

```dockerfile
ENTRYPOINT ["python"]
```

### Easy Interview Answer

> ENTRYPOINT defines the main executable, while CMD usually provides default arguments or a default command.

---

## Q30. What is `EXPOSE`?

`EXPOSE` documents the port on which an application listens inside the container.

```dockerfile
EXPOSE 8000
```

Important:

> `EXPOSE` does not publish the port to your host machine.

For publishing:

```bash
docker run -p 8000:8000 my-api
```

---

## Q31. What is `.dockerignore`?

`.dockerignore` prevents unnecessary files from being copied into the Docker build context.

Example:

```text
.git
__pycache__
*.pyc
.env
venv
node_modules
```

Benefits:

- Smaller build context
- Faster builds
- Better security

---

## Q32. How do you build a Docker image?

```bash
docker build -t my-app .
```

Explanation:

```text
docker build → Build image
-t my-app    → Give image a name
.            → Current directory is build context
```

---

## Q33. What is a Docker image layer?

Each Dockerfile instruction can create a filesystem layer.

Example:

```dockerfile
FROM python:3.12
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```

Docker can reuse unchanged layers, which makes builds faster.

---

# 4. Docker Commands

## Q34. How do you run a container in detached mode?

```bash
docker run -d nginx
```

`-d` means detached/background mode.

---

## Q35. How do you assign a container name?

```bash
docker run --name my-nginx nginx
```

---

## Q36. How do you map ports?

```bash
docker run -p 8080:80 nginx
```

Meaning:

```text
Host Port      Container Port
8080      →    80
```

---

## Q37. How do you restart a container?

```bash
docker restart <container_id>
```

---

## Q38. How do you inspect a container?

```bash
docker inspect <container_id>
```

It provides detailed JSON information about the container.

---

## Q39. How do you check resource usage?

```bash
docker stats
```

It shows:

- CPU
- Memory
- Network
- Block I/O

---

## Q40. How do you remove unused Docker resources?

```bash
docker system prune
```

Be careful because this removes unused resources.

---

# 5. Docker Networking

## Q41. What is Docker networking?

Docker networking allows containers to communicate with:

- Other containers
- Host machine
- External networks

---

## Q42. What is the default Docker network?

Docker provides a default `bridge` network.

Check networks:

```bash
docker network ls
```

---

## Q43. What is a bridge network?

Bridge networking allows containers on the same Docker network to communicate with each other.

Example:

```bash
docker network create my-network
```

Run containers:

```bash
docker run -d --name api --network my-network my-api
docker run -d --name db --network my-network mysql
```

The API can communicate with the database using:

```text
db
```

as the hostname.

---

## Q44. Why should we use a custom Docker network?

Custom networks provide:

- Better isolation
- Container-to-container communication
- DNS-based service discovery
- Cleaner architecture

---

## Q45. What is host networking?

Host networking makes the container use the host's network stack.

Example:

```bash
docker run --network host nginx
```

It reduces network isolation and is mainly useful in specific performance/networking scenarios.

---

# 6. Docker Volumes

## Q46. What is a Docker volume?

A Docker volume is used to persist data outside the container's writable layer.

---

## Q47. Why are volumes needed?

Containers are generally treated as ephemeral.

If a container is removed:

```text
Container
   ↓
Deleted
   ↓
Container data can be lost
```

With a volume:

```text
Container
    ↓
Volume
    ↓
Persistent Data
```

---

## Q48. How do you create a volume?

```bash
docker volume create my-volume
```

---

## Q49. How do you use a volume?

```bash
docker run -v my-volume:/data nginx
```

---

## Q50. Volume vs bind mount?

### Volume

Managed by Docker:

```bash
docker run -v my-volume:/data nginx
```

### Bind Mount

Uses a host directory:

```bash
docker run -v ./data:/data nginx
```

### Interview Answer

> Volumes are managed by Docker, while bind mounts directly map a host path into the container.

---

# 7. Docker Compose

## Q51. What is Docker Compose?

Docker Compose is used to define and run multi-container applications.

Example architecture:

```text
        Docker Compose
             |
    ---------------------
    |         |         |
  FastAPI   Redis     PostgreSQL
```

---

## Q52. What is `docker-compose.yml`?

It is a YAML file used to define services, networks, volumes, environment variables, and other Docker configuration.

Modern command:

```bash
docker compose up
```

---

## Q53. Example Docker Compose file

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db

  db:
    image: postgres:16
    environment:
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
```

---

## Q54. How do you start Docker Compose?

```bash
docker compose up
```

Background:

```bash
docker compose up -d
```

---

## Q55. How do you stop Docker Compose?

```bash
docker compose down
```

---

## Q56. Difference between Docker and Docker Compose?

| Docker | Docker Compose |
|---|---|
| Runs containers | Manages multiple services |
| CLI commands | YAML configuration |
| Good for individual containers | Good for multi-container applications |

---

# 8. Docker and FastAPI

## Q57. How do you Dockerize a FastAPI application?

Project:

```text
fastapi-project/
│
├── app.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

### app.py

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Docker"}
```

### requirements.txt

```text
fastapi
uvicorn
```

### Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build:

```bash
docker build -t fastapi-app .
```

Run:

```bash
docker run -d -p 8000:8000 fastapi-app
```

Open:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

---

## Q58. Why use `0.0.0.0` in FastAPI Docker?

Inside a container, the application must listen on an interface accessible from outside the container.

Therefore:

```bash
--host 0.0.0.0
```

is commonly used.

If the application listens only on:

```text
127.0.0.1
```

it may not be reachable through the published Docker port.

---

## Q59. How do you pass environment variables to a container?

Command line:

```bash
docker run -e DATABASE_URL="postgresql://user:pass@db/app" my-api
```

Or with an environment file:

```bash
docker run --env-file .env my-api
```

---

## Q60. Should secrets be hardcoded in a Dockerfile?

No.

Bad:

```dockerfile
ENV API_KEY="my-secret-key"
```

Better:

```bash
docker run -e API_KEY="$API_KEY" my-api
```

For production, use a proper secrets-management solution.

---

# 9. Docker Security

## Q61. Is a Docker container a virtual machine?

No.

A container shares the host operating system kernel, while a virtual machine generally includes a full guest operating system.

```text
Virtual Machine:

Hardware
   ↓
Host OS
   ↓
Hypervisor
   ↓
Guest OS
   ↓
Application
```

Docker:

```text
Hardware
   ↓
Host OS
   ↓
Docker Engine
   ↓
Containers
   ↓
Applications
```

---

## Q62. Container vs Virtual Machine?

| Container | VM |
|---|---|
| Lightweight | Heavier |
| Shares host kernel | Has guest OS |
| Starts quickly | Usually slower |
| Lower resource usage | Higher resource usage |
| Good for microservices | Strong OS-level isolation |

---

## Q63. How can you make Docker images more secure?

Use:

- Minimal base images
- Trusted images
- Non-root users
- `.dockerignore`
- Dependency scanning
- Regular updates
- No hardcoded secrets
- Multi-stage builds
- Specific image versions

---

## Q64. Why should containers not run as root?

Running as root can increase the impact of a container compromise.

Example:

```dockerfile
RUN useradd -m appuser
USER appuser
```

---

## Q65. What is a multi-stage Docker build?

Multi-stage builds use multiple `FROM` instructions to separate build dependencies from the final runtime image.

Example:

```dockerfile
FROM python:3.12 AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --prefix=/install -r requirements.txt


FROM python:3.12-slim

COPY --from=builder /install /usr/local

WORKDIR /app

COPY . .

CMD ["python", "app.py"]
```

Benefits:

- Smaller final image
- Fewer unnecessary files
- Better security

---

# 10. Docker in Production

## Q66. What is container orchestration?

Container orchestration means automatically managing containers at scale.

Common platform:

```text
Kubernetes
```

It can manage:

- Deployment
- Scaling
- Networking
- Service discovery
- Self-healing
- Rolling updates

---

## Q67. Docker vs Kubernetes?

Docker is primarily used for containerization.

Kubernetes is a container orchestration platform.

Simple:

```text
Docker
  ↓
Create & Run Containers

Kubernetes
  ↓
Manage Containers at Scale
```

---

## Q68. What is a container registry?

A container registry stores Docker images.

Examples:

- Docker Hub
- Amazon ECR
- Google Artifact Registry
- Azure Container Registry

Flow:

```text
Developer
   ↓
docker build
   ↓
Docker Image
   ↓
Registry
   ↓
Server / Kubernetes
   ↓
Container
```

---

## Q69. What is CI/CD with Docker?

A typical pipeline:

```text
Git Push
   ↓
CI Pipeline
   ↓
Run Tests
   ↓
Build Docker Image
   ↓
Scan Image
   ↓
Push Image to Registry
   ↓
Deploy
```

---

## Q70. Why is Docker useful for CI/CD?

Because the same container image can be used across:

```text
Development
     ↓
Testing
     ↓
Staging
     ↓
Production
```

This reduces environment differences.

---

# 11. Scenario-Based Questions

## Q71. Your FastAPI application works locally but not inside Docker. What will you check?

I would check:

1. Dockerfile
2. Dependencies
3. Application host
4. Application port
5. Port mapping
6. Environment variables
7. Container logs
8. File paths
9. Network connectivity

Commands:

```bash
docker logs <container>
docker inspect <container>
docker ps
```

For FastAPI:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

---

## Q72. Container exits immediately. What will you do?

First check:

```bash
docker ps -a
```

Then:

```bash
docker logs <container_id>
```

Common reasons:

- Application crashed
- Wrong CMD
- Missing dependency
- Configuration error
- Main process finished

---

## Q73. Your container cannot connect to PostgreSQL. What will you check?

Check:

1. Both containers are on the same Docker network.
2. PostgreSQL container is running.
3. Correct hostname.
4. Correct port.
5. Username/password.
6. Database name.

Inside Docker Compose, don't normally use:

```text
localhost
```

for another service.

Use the service name:

```text
db
```

Example:

```text
postgresql://admin:password@db:5432/mydb
```

---

## Q74. Your Docker image is very large. How can you reduce it?

I would:

- Use a slim/minimal base image.
- Add `.dockerignore`.
- Use multi-stage builds.
- Remove unnecessary packages.
- Avoid copying unnecessary files.
- Clean package caches.

---

## Q75. Your Docker build is very slow. How can you improve it?

Use Docker layer caching effectively.

Instead of:

```dockerfile
COPY . .
RUN pip install -r requirements.txt
```

Prefer:

```dockerfile
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
```

If only application code changes, Docker can reuse the dependency installation layer.

---

## Q76. A database container was deleted and data disappeared. Why?

Because container storage is not a reliable persistence mechanism.

Use a volume:

```yaml
services:
  db:
    image: postgres:16
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

---

## Q77. How would you deploy a FastAPI Docker application?

Typical flow:

```text
Code
 ↓
GitHub
 ↓
CI/CD
 ↓
Docker Build
 ↓
Docker Image
 ↓
Container Registry
 ↓
Cloud Server / Kubernetes
 ↓
FastAPI Container
```

---

## Q78. How would you debug a high CPU container?

First:

```bash
docker stats
```

Then inspect:

```bash
docker logs <container_id>
```

I would check:

- Infinite loops
- Heavy computation
- Memory pressure
- Too many requests
- Application bottlenecks
- Database queries

---

# 12. Advanced Docker Questions

## Q79. What is a Docker layer cache?

Docker caches layers created during image building.

If an instruction and its inputs have not changed, Docker can reuse the cached layer.

This makes builds faster.

---

## Q80. What is Docker build context?

The build context is the set of files available to Docker during `docker build`.

Example:

```bash
docker build -t my-app .
```

The `.` means the current directory is the build context.

---

## Q81. What is `docker tag`?

It assigns another name/tag to an image.

```bash
docker tag my-app username/my-app:v1
```

---

## Q82. How do you push an image to Docker Hub?

Login:

```bash
docker login
```

Tag:

```bash
docker tag my-app username/my-app:v1
```

Push:

```bash
docker push username/my-app:v1
```

---

## Q83. What is a health check?

A health check determines whether an application inside a container is healthy.

Example:

```dockerfile
HEALTHCHECK --interval=30s --timeout=5s \
  CMD curl -f http://localhost:8000/health || exit 1
```

---

## Q84. What is restart policy?

Docker can automatically restart containers.

Example:

```bash
docker run --restart unless-stopped my-api
```

Common policies:

```text
no
always
on-failure
unless-stopped
```

---

## Q85. What is Docker logging?

Docker captures container stdout/stderr and provides commands to inspect logs.

```bash
docker logs my-api
```

Follow:

```bash
docker logs -f my-api
```

---

## Q86. What is an ephemeral container?

An ephemeral container is a container intended to be temporary.

The application should ideally store persistent data outside the container, such as in:

- Database
- Docker volume
- Object storage

---

## Q87. What is immutable infrastructure?

Immutable infrastructure means that deployed infrastructure is not modified manually.

Instead:

```text
New Code
   ↓
New Image
   ↓
New Container
   ↓
Replace Old Container
```

This creates predictable deployments.

---

## Q88. What is zero-downtime deployment?

A deployment strategy where users continue to access the application while a new version is deployed.

Common approaches:

- Rolling deployment
- Blue-green deployment
- Canary deployment

---

## Q89. What is blue-green deployment?

Two environments are maintained:

```text
Blue → Current Production
Green → New Version
```

After testing Green:

```text
Traffic
   ↓
Green
```

If there is a problem, traffic can be switched back to Blue.

---

## Q90. What is canary deployment?

A new version is initially deployed to a small percentage of users.

Example:

```text
95% → Old Version
5%  → New Version
```

If everything works:

```text
50% → New
50% → Old
```

Eventually:

```text
100% → New
```

---

# 13. Quick Revision

## Q91. What is the difference between Docker and Docker Engine?

Docker is the broader platform/ecosystem.

Docker Engine is the core engine responsible for building and running containers.

---

## Q92. What is the difference between `docker stop` and `docker kill`?

### docker stop

Gracefully asks the container process to stop.

```bash
docker stop my-api
```

### docker kill

Immediately sends a kill signal by default.

```bash
docker kill my-api
```

---

## Q93. What is the difference between `docker exec` and `docker attach`?

### `docker exec`

Runs a new command inside a running container.

```bash
docker exec -it my-api bash
```

### `docker attach`

Attaches your terminal to the main process of the container.

---

## Q94. What is `docker cp`?

It copies files between the host and container.

Host → container:

```bash
docker cp app.py my-container:/app/
```

Container → host:

```bash
docker cp my-container:/app/log.txt .
```

---

## Q95. How do you rename a container?

```bash
docker rename old-name new-name
```

---

## Q96. How do you see container processes?

```bash
docker top <container_id>
```

---

## Q97. How do you check Docker disk usage?

```bash
docker system df
```

---

## Q98. What is a dangling image?

An image layer that no longer has a useful tag/reference is often called a dangling image.

You can inspect:

```bash
docker images
```

Cleanup can be performed carefully with:

```bash
docker image prune
```

---

## Q99. What is the most important Docker concept for an interview?

Remember this:

```text
Dockerfile
    ↓
docker build
    ↓
Docker Image
    ↓
docker run
    ↓
Docker Container
```

---

## Q100. Explain Docker in 30 seconds.

### English

> Docker is a containerization platform used to package applications with their dependencies into lightweight, isolated containers. A Dockerfile defines how an image is built. The image acts as a blueprint, and a container is a running instance of that image. Docker helps maintain consistent environments across development, testing, and production.

### Hinglish

> Docker ek containerization platform hai jo application aur uski dependencies ko ek isolated container mein package karta hai. Dockerfile se image build hoti hai, image ek blueprint hoti hai, aur container us image ka running instance hota hai. Docker development se production tak same environment maintain karne mein help karta hai.

---

# 🔥 Most Important Docker Commands

```bash
# Check Docker
docker --version

# Download image
docker pull python:3.12

# List images
docker images

# Build image
docker build -t my-app .

# Run container
docker run my-app

# Run in background
docker run -d my-app

# Port mapping
docker run -p 8000:8000 my-app

# List running containers
docker ps

# List all containers
docker ps -a

# Stop
docker stop <container>

# Start
docker start <container>

# Restart
docker restart <container>

# Remove container
docker rm <container>

# Remove image
docker rmi <image>

# Logs
docker logs <container>

# Follow logs
docker logs -f <container>

# Enter container
docker exec -it <container> bash

# Container resource usage
docker stats

# Inspect container
docker inspect <container>

# List networks
docker network ls

# Create network
docker network create my-network

# List volumes
docker volume ls

# Create volume
docker volume create my-volume

# Compose
docker compose up
docker compose up -d
docker compose down

# Docker disk usage
docker system df

# Cleanup unused resources
docker system prune
```

---

# ⭐ Interview Cheat Sheet

Remember these 10 points:

1. **Docker = Containerization platform**
2. **Image = Blueprint**
3. **Container = Running instance of image**
4. **Dockerfile = Instructions to build image**
5. **Docker Hub = Image registry**
6. **Volume = Persistent data**
7. **Network = Container communication**
8. **Docker Compose = Multi-container application management**
9. **Kubernetes = Container orchestration**
10. **`docker build` → Image → `docker run` → Container**

---

# 🎯 FastAPI + Docker Architecture

```text
                    Internet
                       |
                       v
                  Load Balancer
                       |
                       v
              +------------------+
              | Docker Container |
              |     FastAPI      |
              |    Uvicorn       |
              +------------------+
                       |
             ---------------------
             |                   |
             v                   v
        PostgreSQL             Redis
        Container             Container
             |                   |
             v                   v
          Volume              Volume
```

---

# 🎯 AI/ML Application + Docker

For an AI/ML project:

```text
                 User
                   |
                   v
              FastAPI
                   |
              Docker Container
                   |
       +-----------+-----------+
       |                       |
       v                       v
  ML Model                 Vector DB
       |                       |
       v                       v
  Scikit-learn              Qdrant/
  /TensorFlow               Pinecone
       |
       v
   Prediction
```

Docker helps package:

- Python
- FastAPI
- ML libraries
- Model files
- Application code
- Runtime configuration

into a reproducible deployment environment.

---

# 🏆 Final Interview Tip

When answering Docker questions, follow this structure:

```text
Definition
    ↓
Why it is used
    ↓
Simple example
    ↓
Command/code if needed
```

Example:

**Q: What is Docker Volume?**

> A Docker volume is a storage mechanism used to persist data outside the container's writable layer. It is useful for databases because container data can be lost when the container is removed. For example, PostgreSQL data can be stored in a Docker volume so it survives container recreation.

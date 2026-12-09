# FastAPI for Machine Learning (CampusX)

Playlist: https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ

## 1. Learning Path

```mermaid
flowchart LR
    API["APIs & HTTP"] --> Params["Path & Query Params"]
    Params --> Pydantic["Pydantic v2 Schemas"]
    Pydantic --> CRUD["POST / PUT / DELETE"]
    CRUD --> ML["Serve ML Model"]
    ML --> Harden["Improve API"]
    Harden --> Docker["Dockerize App"]
    Docker --> AWS["Deploy on AWS"]
```

---

## 2. Playlist Curriculum (13 Videos, ~8h 54m)

| # | Video | Runtime | Focus |
| :--- | :--- | :--- | :--- |
| 1 | What is an API? | 46:37 | Request/response model and why APIs wrap ML |
| 2 | FastAPI Philosophy & Setup | 42:07 | ASGI, Swagger docs (`/docs`), first route |
| 3 | HTTP Methods in FastAPI | 27:01 | `GET`, `POST`, `PUT`, `DELETE` semantics |
| 4 | Path & Query Params | 41:12 | Resource IDs vs filters, sorting, defaults |
| 5 | Pydantic Crash Course | 1:25:31 | `BaseModel`, `Field`, validators, nested models |
| 6 | POST & Request Body | 35:42 | Validated JSON payloads and create flows |
| 7 | PUT & DELETE | 31:11 | Updating and removing records cleanly |
| 8 | Serving ML Models with FastAPI | 46:37 | Load artifact once, validate features, predict |
| 9 | Improving the FastAPI API | 40:35 | Response schema, health check, cleaner errors |
| 10 | Docker for Machine Learning | 1:26:45 | Images, containers, layers, ports |
| 11 | FastAPI + Docker | 19:22 | Containerize the inference service |
| 12 | Deploy FastAPI on AWS | — | Run the containerized API on cloud infra |
| 13 | FastAPI Course Launch | — | Series overview and roadmap |

*Order follows the build sequence; the playlist also includes a launch video.*

---

## 3. Minimal ML Inference Service (`app.py`)

```python
from contextlib import asynccontextmanager
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL = {}


def load_model():
    # Replace with joblib.load("model.joblib")
    return {"threshold": 0.5}


@asynccontextmanager
async def lifespan(app: FastAPI):
    MODEL["clf"] = load_model()
    yield
    MODEL.clear()


app = FastAPI(title="ML Inference API", lifespan=lifespan)


class PredictRequest(BaseModel):
    age: int = Field(gt=0, lt=120)
    bmi: float = Field(gt=10, lt=80)
    smoker: bool


class PredictResponse(BaseModel):
    risk_tier: Literal["low", "high"]
    score: float


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": "clf" in MODEL}


@app.post("/predict", response_model=PredictResponse)
def predict(payload: PredictRequest):
    if "clf" not in MODEL:
        raise HTTPException(status_code=503, detail="Model not ready")

    raw = 0.005 * payload.age + 0.01 * payload.bmi + (0.25 if payload.smoker else 0.0)
    score = round(min(max(raw, 0.0), 0.99), 3)
    tier = "high" if score >= MODEL["clf"]["threshold"] else "low"
    return PredictResponse(risk_tier=tier, score=score)
```

Run locally:

```bash
pip install fastapi "uvicorn[standard]" pydantic
uvicorn app:app --reload
```

---

## 4. Parameter & Method Cheat Sheet

| Input Location | Example | Use For |
| :--- | :--- | :--- |
| Path parameter | `/patients/{patient_id}` | Identify one resource |
| Query parameter | `/patients?sort_by=bmi&order=desc` | Filter, sort, paginate |
| Request body | `POST /predict` with JSON | Structured features or new records |

* Use `response_model=...` so internal fields never leak and output shape stays locked.
* Return `404` for missing IDs, `422` for schema failures, and `503` if model artifacts failed to load.

---

## 5. Containerizing the Service (`Dockerfile`)

```dockerfile
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t ml-fastapi:latest .
docker run -d --name ml-api -p 8000:8000 ml-fastapi:latest
```

Bind Uvicorn to `0.0.0.0` inside Docker—`127.0.0.1` stays unreachable from outside the container.

---

## 6. Production Checks Before AWS

* **Load once at startup:** Never call `joblib.load(...)` or `pickle.load(...)` inside `/predict`.
* **Pin versions:** Match `scikit-learn`, `numpy`, and Python versions between training and Docker.
* **Keep `def` vs `async def` straight:** Use plain `def` for CPU-bound `model.predict(...)` so FastAPI runs it in a threadpool instead of blocking the event loop.
* **Watch model size:** Keep large weights out of Git; pull versioned artifacts at build or startup.
* **Add TLS and limits:** Put HTTPS, auth, and request-size/rate limits in front of Uvicorn.

---

## 7. Interview Questions & Answers (Simple Words)

1. **Why load an ML model in `lifespan` instead of inside `/predict`?**
   * **Answer:** Loading from disk on every request makes the API slow and wastes RAM. Load it once when the server starts and reuse it.

2. **When should a route use `def` instead of `async def`?**
   * **Answer:** Use `def` for blocking work like `model.predict()`. FastAPI runs `def` routes in a worker thread so one request does not freeze other users.

3. **Path parameter vs query parameter—how do you pick?**
   * **Answer:** Path parameters name *which item* you want (`/patients/42`). Query parameters tweak *how* you want it (`?sort_by=bmi`).

4. **Why set `response_model` if Pydantic already checks the input?**
   * **Answer:** Input checks protect your code; `response_model` protects your callers. It guarantees the output shape and drops extra fields you did not mean to send.

5. **Why does FastAPI return `422` instead of `400` on bad JSON fields?**
   * **Answer:** The JSON syntax is valid, so the server understood the request, but a field broke your schema rules (wrong type or failed `Field` check).

6. **Why does a container work locally yet fail when Uvicorn uses `127.0.0.1`?**
   * **Answer:** `127.0.0.1` only listens inside that container. Use `--host 0.0.0.0` so port mapping (`-p 8000:8000`) can reach it.

7. **Why do pickled models break after a Docker rebuild?**
   * **Answer:** Unpinned `pip install` pulls newer `scikit-learn` or `numpy` versions that cannot always read older pickles. Pin exact versions in `requirements.txt`.

8. **What makes `/health` actually useful for ML?**
   * **Answer:** Returning `"ok"` is not enough if the model failed to load. Check that the model object is ready and return `503` if it is missing.
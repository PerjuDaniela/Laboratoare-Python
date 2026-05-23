# Task Management API

## Descriere
API pentru gestionarea sarcinilor folosind:
- FastAPI
- SQLite
- Pydantic

---

## Instalare

pip install fastapi uvicorn pydantic

---

## Pornirea serverului

uvicorn main:app --reload

---

## Deschiderea aplicației

http://127.0.0.1:8000/docs

---

## Endpoint-uri

GET /
GET /tasks
GET /tasks/{task_id}
POST /tasks
PUT /tasks/{task_id}
PATCH /tasks/{task_id}/complete
DELETE /tasks/{task_id}
GET /tasks/search
GET /tasks/stats
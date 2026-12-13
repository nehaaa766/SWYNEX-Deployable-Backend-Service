# SWYNEX Deployable Backend Service

A deployable Student Management REST API built with Python, FastAPI, SQLAlchemy, and SQLite/PostgreSQL. This project extends the database and CRUD work with health monitoring, sample data, Docker support, and deployment configuration.

## Features

- REST API with Create, Read, Update, and Delete operations for students.
- SQLAlchemy database layer.
- SQLite for local development; PostgreSQL through `DATABASE_URL` for deployment.
- Request validation, unique email checks, and useful HTTP errors.
- Database-aware health endpoint at `/health`.
- Swagger documentation at `/docs`.
- Repeatable sample-data script.
- Dockerfile and Render Blueprint deployment configuration.

## Project structure

```text
SWYNEX-Deployable-Backend-Service/
├── main.py
├── seed.py
├── sample_data.json
├── requirements.txt
├── Dockerfile
├── render.yaml
├── .gitignore
└── README.md
```

## Run locally

Requirements: Python 3.10+ and pip.

```bash
git clone https://github.com/YOUR-USERNAME/SWYNEX-Deployable-Backend-Service.git
cd SWYNEX-Deployable-Backend-Service

python -m venv .venv
```

Activate the environment:

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies and create sample records:

```bash
pip install -r requirements.txt
python seed.py
uvicorn main:app --reload
```

Local API: `http://127.0.0.1:8000`

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

By default, local development uses `students.db`, created automatically in the project directory.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome and useful links |
| GET | `/health` | Checks API and database connectivity |
| POST | `/students` | Create a student |
| GET | `/students` | List all students |
| GET | `/students/{student_id}` | Get one student |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

### Sample request: create a student

```json
{
  "name": "Meera Joshi",
  "email": "meera@example.com",
  "course": "Machine Learning",
  "age": 20
}
```

Example with curl:

```bash
curl -X POST "http://127.0.0.1:8000/students" \
  -H "Content-Type: application/json" \
  -d '{"name":"Meera Joshi","email":"meera@example.com","course":"Machine Learning","age":20}'
```

Read records:

```bash
curl "http://127.0.0.1:8000/students"
curl "http://127.0.0.1:8000/students/1"
```

Update a record:

```bash
curl -X PUT "http://127.0.0.1:8000/students/1" \
  -H "Content-Type: application/json" \
  -d '{"course":"Artificial Intelligence"}'
```

Delete a record:

```bash
curl -X DELETE "http://127.0.0.1:8000/students/1"
```

## Sample data

Run `python seed.py` to insert three sample students. The script checks email addresses first, so running it more than once will not add duplicate sample records. `sample_data.json` contains the same sample payloads for reference.

## Validation and error handling

- Name and course must contain 2–100 non-blank characters.
- Email is validated and normalized to lowercase.
- Email addresses must be unique.
- Age must be between 16 and 100.
- Invalid input returns `422`.
- Duplicate email returns `409`.
- Missing student returns `404`.
- Database unavailable at health-check time returns `503`.

## Deployment on Render

This repository includes `render.yaml` to describe a Render web service and a managed PostgreSQL database.

1. Push this repository to GitHub.
2. Sign in to [Render](https://render.com/).
3. Choose **New +** → **Blueprint**.
4. Connect your GitHub repository.
5. Render reads `render.yaml`; review the web service and database resources.
6. Apply the Blueprint and wait for the deployment to finish.
7. Open the service URL provided by Render and check `/health` and `/docs`.

The Blueprint supplies `DATABASE_URL` from the managed PostgreSQL database. Render supplies the service `PORT`; the start command binds Uvicorn to `0.0.0.0` and that port.

**Live service URL:** Add your actual Render URL here after deployment, for example `https://your-service-name.onrender.com`. Do not submit the example as a real URL.

### Deployment notes

- Keep database credentials in the hosting provider's environment variables; never commit secrets.
- The deployed service uses PostgreSQL through `DATABASE_URL`.
- Local runs use SQLite when `DATABASE_URL` is not set.
- The included `seed.py` can be run from the service shell after deployment if you want sample records in the hosted database. Run it only after deployment and only once as needed.

## Run with Docker

Build and run:

```bash
docker build -t swynex-backend .
docker run --rm -p 8000:8000 swynex-backend
```

This default Docker command uses the local SQLite database inside the container. For persistent production data, configure `DATABASE_URL` to point to a managed PostgreSQL database and ensure the host is reachable.

## Technologies

Python, FastAPI, SQLAlchemy, SQLite, PostgreSQL, Pydantic, Uvicorn, Docker, and Render.

## Learning outcomes

This project demonstrates how to package and document a backend service for another developer, configure local and hosted databases, provide sample data, expose a health-check endpoint, and prepare a repeatable deployment workflow.

## Author

Created as part of the SWYNEX internship Task 4.

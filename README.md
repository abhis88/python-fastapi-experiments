# Python FastAPI Experiments

A small FastAPI project: a "Tea House" REST API with basic CRUD operations on an in-memory list of teas.

## Features

- FastAPI app with automatic interactive docs (Swagger UI and ReDoc)
- Pydantic model validation
- CRUD endpoints for teas (stored in memory, so data resets on restart)

## Requirements

- Python 3.10+
- Dependencies listed in `requirements.txt`

## Setup

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Running the app

```bash
uvicorn main:app --reload
```

The API is served at <http://127.0.0.1:8000>.

| URL | Description |
| --- | --- |
| <http://127.0.0.1:8000/docs> | Swagger UI |
| <http://127.0.0.1:8000/redoc> | ReDoc |

## Data model

```json
{
  "id": 1,
  "name": "Darjeeling",
  "origin": "India"
}
```

| Field | Type | Description |
| --- | --- | --- |
| `id` | int | Unique tea identifier |
| `name` | string | Tea name |
| `origin` | string | Country/region of origin |

## API endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/teas` | List all teas |
| POST | `/teas` | Add a new tea |
| PUT | `/teas/{tea_id}` | Update the tea with the given id |
| DELETE | `/teas/{tea_id}` | Delete the tea with the given id |

If a tea is not found, update and delete return `{"error": "Tea not found"}`.

### Example requests

```bash
# Welcome message
curl http://127.0.0.1:8000/

# Add a tea
curl -X POST http://127.0.0.1:8000/teas \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Darjeeling", "origin": "India"}'

# List teas
curl http://127.0.0.1:8000/teas

# Update a tea
curl -X PUT http://127.0.0.1:8000/teas/1 \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Assam", "origin": "India"}'

# Delete a tea
curl -X DELETE http://127.0.0.1:8000/teas/1
```

## Project structure

```
.
├── main.py            # FastAPI application and routes
├── requirements.txt   # Python dependencies
└── README.md
```

## Notes

- Storage is an in-memory list; there is no database or persistence.
- Not intended for production use.

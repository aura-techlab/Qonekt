# IRL Link API

A small FastAPI backend for managing user profiles and meetup requests using Supabase.

## Setup

1. Create and activate a Python virtual environment (optional but recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Create a `.env` file in the project root with the following keys:

```
SUPABASE_URL=https://<your-project>.supabase.co
SUPABASE_KEY=<your-supabase-service-role-or-anon-key>
```

## Running Backend

Start the API server:

```powershell
python -m uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

## Running Frontend

From the project root, you can serve the frontend using any simple static server. For example, using Python:

```powershell
cd frontend
python -m http.server 5173
```

Then open `http://localhost:5173` in your browser.

> The frontend does not require any build step; it uses a small vanilla JS UI that talks to the backend.

## Endpoints

- `GET /` - health check
- `GET /discover/{university}` - list profiles by university
- `POST /profiles` - create a profile
- `GET /profiles/{user_id}` - read a profile
- `POST /requests/linkup` - send a linkup request
- `GET /requests/user/{user_id}` - get requests for a user

## Notes

- This project uses the Supabase REST API directly via `requests` to avoid heavy SDK dependencies.
- You can extend authentication and authorization logic in `app/core/security.py`.
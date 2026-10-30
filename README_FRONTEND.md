# PeopleDesk frontend refresh

This update redesigns **only** `frontend/app.py`. The FastAPI backend files and API routes are kept unchanged. The interface remains Streamlit and continues to call the same endpoints and send the same payload fields.

## Run it on Windows

1. Open two terminals in the `employee_fastapi` project folder.
2. Start the API in terminal 1 (use the same Python environment you already use for the project):

   ```powershell
   cd backend
   uvicorn main:app --reload
   ```

3. Start the frontend in terminal 2:

   ```powershell
   cd frontend
   streamlit run app.py
   ```

4. Open the local Streamlit URL shown in the terminal, usually `http://localhost:8501`.

The frontend expects the API at `http://127.0.0.1:8000` by default. If your API is hosted elsewhere, set `EMPLOYEE_API_URL` before starting Streamlit.

> Note: the backend database configuration was deliberately not changed. Make sure your existing PostgreSQL database and credentials are working before launching the app.

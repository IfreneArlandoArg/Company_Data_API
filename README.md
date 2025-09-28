# FastAPI Company Data API

## What is the project?
This project is a RESTful API built with FastAPI for managing company-related data, including employees, departments, projects, and locations. Data is stored in a JSON file for simplicity and easy persistence.

## Problem & Solution (Use Case)
**Problem:** Many small businesses and teams need a simple, secure way to manage and share company data (employees, departments, projects, locations) without the complexity of a full database setup.

**Solution:** This API provides endpoints to create, update, retrieve, and manage company data, protected by JWT authentication. All changes are saved to a JSON file, making it easy to deploy and maintain without database administration.

## Tech Stack
- **Python 3.11**
- **FastAPI** (web framework)
- **Pydantic** (data validation)
- **PyJWT** (JWT authentication)
- **Uvicorn** (ASGI server)

## Project Structure
```
FastAPI_Test/
├── main.py
├── src_data/
│   ├── models.py
│   ├── company_data.py
│   ├── auth.py
│   └── data/
│       └── company_data.json
├── src_routes/
│   └── endpoints.py
└── generate_token.py
```

## Quick Tutorial: How to Run
1. **Install dependencies**
   ```powershell
   pip install fastapi uvicorn pydantic pyjwt
   ```
2. **Generate a JWT token**
   ```powershell
   python src_data/Security/generate_token.py
   ```
   Copy the token output for use in API requests.
3. **Start the API server**
   ```powershell
   uvicorn main:app --reload
   ```
4. **Access the API docs**
   Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser.
5. **Authorize requests**
   - Click "Authorize" in Swagger UI.
   - Enter your JWT token as: `Bearer <your_token>`

## Endpoints Overview
- `GET /Employees`, `POST /Employees`, `PUT /Employees/{id}`
- `GET /Departments`, `POST /Departments`, `PUT /Departments/{id}`
- `GET /Projects`, `POST /Projects`, `PUT /Projects/{id}`
- `GET /Locations`, `POST /Locations`, `PUT /Locations/{id}`

All endpoints require JWT authentication.

## Data Persistence
- All changes are saved to `src_data/data/company_data.json`.
- Manual edits to the JSON file are supported.

## Extending the Project
- Add new fields or entities by updating `models.py` and the JSON schema.
- For production, consider switching to a database for scalability.

## Author & Contact
- Created by Ifrene Arlando A
- Email: arlandoifrene@gmail.com

## License
MIT License

---
Feel free to contribute or suggest improvements!

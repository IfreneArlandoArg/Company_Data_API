import jwt

SECRET_KEY = "arlando"  # Use the same key as in your FastAPI app
ALGORITHM = "HS256"

payload = {"user": "admin"}  # You can customize the payload as needed

token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
print(token)

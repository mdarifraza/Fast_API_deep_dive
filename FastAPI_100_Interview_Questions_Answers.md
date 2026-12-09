# FastAPI — 100 Interview Questions & Answers
### Simple English + Hinglish | Fresher to Intermediate

---

## 1. What is FastAPI?

**Answer:**  
FastAPI is a modern Python web framework used to build APIs quickly.

**Hinglish:**  
FastAPI Python ka framework hai jiska use fast and modern APIs banane ke liye hota hai.

---

## 2. Why is FastAPI called fast?

**Answer:**  
FastAPI is fast because it is built on Starlette and uses ASGI. It also uses Pydantic for efficient data validation.

**Hinglish:**  
FastAPI fast hai kyunki ye ASGI aur Starlette par based hai aur asynchronous programming support karta hai.

---

## 3. What is an API?

**Answer:**  
API stands for Application Programming Interface. It allows two software systems to communicate.

**Hinglish:**  
API do applications ke beech communication ka medium hai.

---

## 4. What is REST API?

**Answer:**  
REST API is an API style that uses HTTP methods and resources to communicate with a server.

**Hinglish:**  
REST API mein resources aur HTTP methods jaise GET, POST, PUT, DELETE use hote hain.

---

## 5. What are HTTP methods?

**Answer:**  
Common HTTP methods are GET, POST, PUT, PATCH, and DELETE.

- GET → retrieve data
- POST → create data
- PUT → replace/update data
- PATCH → partial update
- DELETE → remove data

**Hinglish:**  
Ye methods batate hain ki client server par kya operation karna chahta hai.

---

## 6. What is GET?

**Answer:**  
GET is used to retrieve data from a server.

```python
@app.get("/users")
def get_users():
    return {"users": []}
```

**Hinglish:**  
GET ka use data lene ke liye hota hai.

---

## 7. What is POST?

**Answer:**  
POST is commonly used to create a new resource or send data to the server.

```python
@app.post("/users")
def create_user(user: User):
    return user
```

**Hinglish:**  
POST ka use usually new resource create karne ke liye hota hai.

---

## 8. What is PUT?

**Answer:**  
PUT is generally used to replace or completely update a resource.

```python
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    return user
```

**Hinglish:**  
PUT ka use generally complete resource update/replace karne ke liye hota hai.

---

## 9. What is PATCH?

**Answer:**  
PATCH is used for a partial update.

**Hinglish:**  
PATCH mein sirf required fields update karte hain.

Example:

```json
{
  "email": "new@example.com"
}
```

---

## 10. What is DELETE?

**Answer:**  
DELETE is used to remove a resource.

```python
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": "deleted"}
```

**Hinglish:**  
DELETE resource ko remove/delete karta hai.

---

## 11. PUT vs PATCH?

**Answer:**  
PUT generally replaces the complete resource. PATCH updates only selected fields.

**Hinglish:**  
PUT = complete update  
PATCH = partial update

---

## 12. POST vs PUT?

**Answer:**  
POST is commonly used to create a resource. PUT targets a specific resource and is generally idempotent.

**Hinglish:**  
POST usually new resource create karta hai, while PUT specific resource ko update/replace karta hai.

---

## 13. What is idempotency?

**Answer:**  
An operation is idempotent when repeating the same request has the same intended final effect as doing it once.

**Hinglish:**  
Same request baar-baar bhejne par final state same rahe to operation idempotent hai.

GET, PUT and DELETE are generally idempotent. POST is generally not.

---

## 14. What is a status code?

**Answer:**  
An HTTP status code tells the client the result of a request.

Examples:

- 200 → OK
- 201 → Created
- 204 → No Content
- 400 → Bad Request
- 401 → Unauthorized
- 403 → Forbidden
- 404 → Not Found
- 422 → Validation Error
- 500 → Internal Server Error

---

## 15. What is 200 OK?

**Answer:**  
It means the request was successfully processed.

**Hinglish:**  
Request successfully process ho gayi.

---

## 16. What is 201 Created?

**Answer:**  
It means a new resource was successfully created.

**Hinglish:**  
New resource successfully create ho gaya.

---

## 17. What is 204 No Content?

**Answer:**  
The request was successful, but there is no response body.

**Hinglish:**  
Operation successful hai, lekin response body nahi hai.

---

## 18. What is 400 Bad Request?

**Answer:**  
It means the client sent an invalid or malformed request.

---

## 19. What is 401 Unauthorized?

**Answer:**  
It usually means authentication is missing or invalid.

**Hinglish:**  
Client properly authenticated nahi hai.

---

## 20. What is 403 Forbidden?

**Answer:**  
The client is authenticated but does not have permission to perform the operation.

**Hinglish:**  
User logged in hai, lekin uske paas required permission nahi hai.

---

## 21. What is 404 Not Found?

**Answer:**  
The requested resource was not found.

---

## 22. What is 422 in FastAPI?

**Answer:**  
FastAPI commonly returns 422 when request data fails validation.

**Hinglish:**  
Agar request body, query parameter, path parameter etc. expected schema ko follow nahi karta, FastAPI validation error de sakta hai.

---

## 23. What is 500 Internal Server Error?

**Answer:**  
It means an unexpected error occurred on the server.

**Hinglish:**  
Server side par unexpected error aa gaya.

---

# FastAPI Basics

## 24. How do you install FastAPI?

```bash
pip install fastapi uvicorn
```

---

## 25. What is Uvicorn?

**Answer:**  
Uvicorn is an ASGI server used to run FastAPI applications.

**Hinglish:**  
Uvicorn FastAPI application ko run/serve karne ke liye ASGI server hai.

---

## 26. How do you run a FastAPI application?

Suppose the file is `main.py`:

```bash
uvicorn main:app --reload
```

**Meaning:**

- `main` → Python file
- `app` → FastAPI object
- `--reload` → development mein code changes par server reload

---

## 27. What is `FastAPI()`?

```python
from fastapi import FastAPI

app = FastAPI()
```

**Answer:**  
`FastAPI()` creates the main FastAPI application object.

---

## 28. What is a path operation?

**Answer:**  
A path operation connects an HTTP method and URL path to a Python function.

```python
@app.get("/users")
def get_users():
    return []
```

---

## 29. What does `@app.get()` do?

**Answer:**  
It registers a GET endpoint.

---

## 30. What does `@app.post()` do?

**Answer:**  
It registers a POST endpoint.

---

## 31. What does `@app.put()` do?

**Answer:**  
It registers a PUT endpoint.

---

## 32. What does `@app.patch()` do?

**Answer:**  
It registers a PATCH endpoint.

---

## 33. What does `@app.delete()` do?

**Answer:**  
It registers a DELETE endpoint.

---

## 34. What is a path parameter?

**Answer:**  
A path parameter is a value included directly in the URL path.

```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"id": user_id}
```

Request:

```text
/users/101
```

**Hinglish:**  
`101` yahan path parameter hai.

---

## 35. What is a query parameter?

**Answer:**  
A query parameter is sent after `?` in the URL.

```text
/users?age=22
```

Example:

```python
@app.get("/users")
def get_users(age: int):
    return {"age": age}
```

---

## 36. Path parameter vs query parameter?

**Answer:**

```text
/users/101
```

`101` → path parameter

```text
/users?age=22
```

`age=22` → query parameter

**Hinglish:**  
Path URL ka part hota hai. Query parameter `?` ke baad aata hai.

---

## 37. What is a request body?

**Answer:**  
Request body is data sent by the client inside an HTTP request, usually for POST, PUT, and PATCH.

Example:

```json
{
  "name": "Arif",
  "age": 22
}
```

---

## 38. How do you define a request body?

**Answer:**  
Usually with a Pydantic `BaseModel`.

```python
class User(BaseModel):
    name: str
    age: int

@app.post("/users")
def create_user(user: User):
    return user
```

---

## 39. Can GET have a request body?

**Answer:**  
A GET body is not universally prohibited by HTTP, but it is generally discouraged and not commonly used. Query/path parameters are normally preferred.

---

## 40. What is Pydantic?

**Answer:**  
Pydantic is a Python library used for data validation and parsing using type hints.

**Hinglish:**  
Pydantic data ko validate aur parse karne ke liye use hota hai.

---

# Pydantic and Validation

## 41. What is `BaseModel`?

**Answer:**  
`BaseModel` is the main Pydantic class used to create data models.

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```

---

## 42. Why does FastAPI use Pydantic?

**Answer:**  
FastAPI uses Pydantic for request validation, parsing, schemas, and response data validation/serialization.

---

## 43. What happens if request data is invalid?

**Answer:**  
Pydantic validation fails and FastAPI returns a validation error response.

---

## 44. What is `Field()`?

**Answer:**  
`Field()` lets us add constraints and metadata to a Pydantic field.

```python
from pydantic import Field

age: int = Field(gt=18)
```

---

## 45. What is `field_validator`?

**Answer:**  
`field_validator` is used for custom validation or transformation of specific fields.

```python
from pydantic import field_validator

@field_validator("name")
@classmethod
def validate_name(cls, value):
    return value.strip()
```

**Hinglish:**  
Specific field par custom validation lagane ke liye use hota hai.

---

## 46. What is `model_validator`?

**Answer:**  
`model_validator` validates the complete model and is useful for cross-field validation.

Example: password and confirm password must match.

```python
@model_validator(mode="after")
def check_password(self):
    if self.password != self.confirm_password:
        raise ValueError("Passwords do not match")
    return self
```

---

## 47. Field validator vs model validator?

**Answer:**

```text
Field Validator → specific field
Model Validator → complete model / multiple fields
```

---

## 48. What is a computed field?

**Answer:**  
A computed field is a derived value calculated from other model fields.

```python
from pydantic import computed_field

@computed_field
@property
def total(self):
    return self.price * self.quantity
```

**Hinglish:**  
User directly value nahi deta; value automatically calculate hoti hai.

---

## 49. What is a nested model?

**Answer:**  
A Pydantic model used inside another Pydantic model.

```python
class Address(BaseModel):
    city: str
    pincode: int

class User(BaseModel):
    name: str
    address: Address
```

---

## 50. What is serialization?

**Answer:**  
Serialization converts a model/object into a data format such as a dictionary or JSON.

Pydantic v2:

```python
user.model_dump()
user.model_dump_json()
```

---

## 51. What is deserialization?

**Answer:**  
Deserialization converts external data into a validated Pydantic model.

```python
user = User.model_validate(data)
```

---

## 52. `model_dump()` vs `model_dump_json()`?

**Answer:**

```text
model_dump()      → Python dictionary
model_dump_json() → JSON string
```

---

# Response Handling

## 53. What is a response model?

**Answer:**  
A response model defines the structure of data returned by an API.

```python
class UserResponse(BaseModel):
    id: int
    name: str

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    return {"id": user_id, "name": "Arif"}
```

---

## 54. Why use `response_model`?

**Answer:**  
It helps validate, document, and filter the API response.

**Hinglish:**  
Response ka structure controlled and documented rehta hai.

---

## 55. Request model vs response model?

**Answer:**

```text
Request Model  → Client se kya data lena hai
Response Model → Client ko kya data dena hai
```

---

## 56. Why should request and response models sometimes be different?

**Answer:**  
A request may contain fields needed for creation, while the response may contain server-generated fields such as `id` or timestamps.

Example:

```text
UserCreate  → name, email, password
UserResponse → id, name, email, created_at
```

---

## 57. How do you return JSON in FastAPI?

**Answer:**  
Returning a dictionary or Pydantic model is enough in normal FastAPI endpoints.

```python
@app.get("/hello")
def hello():
    return {"message": "Hello"}
```

FastAPI converts it into a JSON response.

---

## 58. What is `JSONResponse`?

**Answer:**  
`JSONResponse` lets us explicitly create a JSON HTTP response, including a custom status code or headers.

```python
from fastapi.responses import JSONResponse

return JSONResponse(
    status_code=201,
    content={"message": "Created"}
)
```

---

## 59. How do you set a status code?

```python
from fastapi import status

@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    return user
```

---

## 60. What is `HTTPException`?

**Answer:**  
`HTTPException` is used to return an HTTP error response.

```python
from fastapi import HTTPException

raise HTTPException(
    status_code=404,
    detail="User not found"
)
```

---

# Error Handling

## 61. How do you handle 404 in FastAPI?

```python
if user is None:
    raise HTTPException(
        status_code=404,
        detail="User not found"
    )
```

---

## 62. Can we create custom exception handlers?

**Answer:**  
Yes. FastAPI allows custom exception handlers.

```python
from fastapi import Request
from fastapi.responses import JSONResponse

@app.exception_handler(MyException)
async def my_handler(request: Request, exc: MyException):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )
```

---

## 63. Why use exception handling?

**Answer:**  
It prevents unexpected crashes and gives clients clear error responses.

**Hinglish:**  
Client ko understandable error dene ke liye exception handling important hai.

---

## 64. What is middleware?

**Answer:**  
Middleware is code that runs around requests and responses.

Flow:

```text
Request
  ↓
Middleware
  ↓
Endpoint
  ↓
Middleware
  ↓
Response
```

---

## 65. What can middleware be used for?

**Answer:**  
Common uses include:

- Logging
- Authentication-related processing
- Timing requests
- Adding headers
- CORS
- Request tracing

---

## 66. What is CORS?

**Answer:**  
CORS stands for Cross-Origin Resource Sharing. It controls whether a browser frontend from one origin can access a backend from another origin.

**Hinglish:**  
Agar frontend aur backend different origins par hain, browser access rules ke liye CORS important hota hai.

---

## 67. How do you enable CORS?

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

# Async and FastAPI

## 68. What is `async def`?

**Answer:**  
`async def` defines an asynchronous function that can work with `await` for non-blocking I/O operations.

```python
@app.get("/users")
async def get_users():
    data = await fetch_data()
    return data
```

---

## 69. `def` vs `async def` in FastAPI?

**Answer:**  
Use `async def` when you have async I/O operations and async libraries.

Use normal `def` for synchronous code.

**Important:**  
Async does not automatically make CPU-heavy code faster.

---

## 70. What is `await`?

**Answer:**  
`await` waits for an async operation without blocking the event loop in the normal async execution model.

Example:

```python
data = await database.fetch_all()
```

---

## 71. What is ASGI?

**Answer:**  
ASGI stands for Asynchronous Server Gateway Interface. It is a standard interface for Python web servers and applications that supports asynchronous behavior.

**Hinglish:**  
ASGI modern Python web apps ko async communication support karne ke liye standard interface deta hai.

---

## 72. WSGI vs ASGI?

**Answer:**

```text
WSGI → traditional synchronous Python web apps
ASGI → async-capable modern Python web apps
```

FastAPI is ASGI-based.

---

## 73. Why is async useful in APIs?

**Answer:**  
It is useful for I/O-heavy work such as network calls, async database calls, and external API calls.

---

# Dependency Injection

## 74. What is dependency injection in FastAPI?

**Answer:**  
Dependency injection lets an endpoint receive reusable functionality or resources automatically.

FastAPI uses `Depends()`.

```python
from fastapi import Depends

def get_db():
    return "database"

@app.get("/users")
def users(db=Depends(get_db)):
    return {"db": db}
```

---

## 75. What is `Depends()`?

**Answer:**  
`Depends()` tells FastAPI to call a dependency and provide its result to the endpoint.

**Hinglish:**  
FastAPI automatically dependency function ko execute karke uska result endpoint ko provide karta hai.

---

## 76. Why use dependency injection?

**Answer:**  
It helps with:

- Database sessions
- Authentication
- Authorization
- Reusable logic
- Configuration
- Testing

---

## 77. Can dependencies depend on other dependencies?

**Answer:**  
Yes. FastAPI supports nested dependency graphs.

---

## 78. What is a database dependency?

**Answer:**  
A database dependency commonly creates or provides a database session and then cleans it up.

Conceptually:

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

# Authentication and Security

## 79. Authentication vs authorization?

**Answer:**

```text
Authentication → Who are you?
Authorization  → What are you allowed to do?
```

**Hinglish:**

```text
Authentication → Aap kaun ho?
Authorization  → Aap kya kar sakte ho?
```

---

## 80. What is JWT?

**Answer:**  
JWT stands for JSON Web Token. It is a token format commonly used to carry claims between a client and server.

Typical flow:

```text
Login
 ↓
Server creates token
 ↓
Client stores token
 ↓
Client sends token
 ↓
Server verifies token
```

---

## 81. Where is JWT commonly sent?

**Answer:**  
A common approach is the `Authorization` header:

```text
Authorization: Bearer <token>
```

---

## 82. What is OAuth2?

**Answer:**  
OAuth2 is an authorization framework used for delegated access.

FastAPI provides security utilities that can be used to implement OAuth2-based authentication flows.

---

## 83. What is password hashing?

**Answer:**  
Password hashing converts a password into a one-way hash before storing it.

**Important:**  
Never store plain-text passwords.

---

# API Documentation

## 84. What is Swagger UI in FastAPI?

**Answer:**  
FastAPI automatically provides interactive API documentation using Swagger UI.

Usually:

```text
/docs
```

Example:

```text
http://127.0.0.1:8000/docs
```

---

## 85. What is ReDoc?

**Answer:**  
ReDoc is another automatically generated API documentation interface.

Usually:

```text
/redoc
```

---

## 86. What is OpenAPI?

**Answer:**  
OpenAPI is a standard specification for describing HTTP APIs.

FastAPI automatically generates an OpenAPI schema.

Usually:

```text
/openapi.json
```

---

## 87. Why is automatic documentation useful?

**Answer:**  
It makes APIs easier to understand, test, and integrate.

**Hinglish:**  
Frontend developers aur other developers directly endpoints test aur understand kar sakte hain.

---

# Database

## 88. How do you connect FastAPI to a database?

**Answer:**  
You can use database libraries or ORMs such as SQLAlchemy, SQLModel, async database libraries, or database-specific drivers.

Typical flow:

```text
FastAPI
   ↓
Service/CRUD layer
   ↓
Database layer
   ↓
Database
```

---

## 89. What is SQLAlchemy?

**Answer:**  
SQLAlchemy is a Python SQL toolkit and ORM commonly used to work with relational databases.

**Hinglish:**  
SQLAlchemy database ke saath Python objects aur SQL ke through kaam karne ke liye use hota hai.

---

## 90. Pydantic vs SQLAlchemy?

**Answer:**

```text
Pydantic  → validation / API schemas
SQLAlchemy → database operations / ORM
```

They solve different problems.

---

# Architecture and Real Projects

## 91. How would you structure a FastAPI project?

A common structure:

```text
app/
├── main.py
├── api/
│   └── routes/
├── schemas/
├── models/
├── services/
├── repositories/
├── database/
├── core/
└── tests/
```

**Hinglish:**  
Large project mein sab code ek file mein nahi rakhna chahiye.

---

## 92. What is a router in FastAPI?

**Answer:**  
`APIRouter` helps organize endpoints into separate modules.

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/users")
def get_users():
    return []
```

Then include it:

```python
app.include_router(router)
```

---

## 93. Why use `APIRouter`?

**Answer:**  
It keeps large applications modular and easier to maintain.

**Hinglish:**  
Users, products, authentication jaise endpoints ko separate files/modules mein organize kar sakte hain.

---

## 94. What is a service layer?

**Answer:**  
The service layer contains business logic.

Example:

```text
Route
 ↓
Service
 ↓
Repository
 ↓
Database
```

**Hinglish:**  
Business logic ko route function se separate rakhne ke liye service layer useful hai.

---

## 95. What is a repository layer?

**Answer:**  
A repository layer handles data-access operations such as database queries.

**Hinglish:**  
Repository ka main kaam database se data read/write karna hota hai.

---

## 96. How would you secure a FastAPI API?

**Answer:**

Common steps:

1. Authentication
2. Authorization
3. Password hashing
4. HTTPS
5. Input validation
6. Proper CORS configuration
7. Rate limiting
8. Secure secrets management
9. Logging and monitoring
10. Avoid exposing sensitive data

---

## 97. How do you test a FastAPI API?

**Answer:**  
FastAPI provides `TestClient` for testing endpoints.

Example:

```python
from fastapi.testclient import TestClient

client = TestClient(app)

def test_users():
    response = client.get("/users")
    assert response.status_code == 200
```

---

## 98. What is FastAPI `TestClient`?

**Answer:**  
`TestClient` allows us to call FastAPI endpoints in tests without running a real external server.

---

## 99. How would you design a FastAPI API for an AI/LLM application?

**Answer:**  
A simple architecture could be:

```text
Client
  ↓
FastAPI
  ↓
Authentication
  ↓
API Router
  ↓
Service Layer
  ↓
LLM / Agent / RAG
  ↓
Vector DB / SQL DB / External APIs
  ↓
Response
```

For an AI application, I would also consider:

- Async external calls
- Streaming responses
- Request validation
- Timeouts
- Retries
- Logging
- Token/cost tracking
- Rate limiting
- Authentication
- Observability

**Hinglish:**  
AI project mein FastAPI ko backend/API layer ki tarah use kar sakte hain, aur uske peeche LangChain/LangGraph, LLM, vector DB, SQL DB etc. connect kar sakte hain.

---

## 100. Explain FastAPI in an interview in 1 minute.

### English Answer

> FastAPI is a modern Python web framework for building APIs. It is based on Starlette and uses Pydantic for data validation. It supports asynchronous programming through ASGI and provides automatic OpenAPI documentation with Swagger UI and ReDoc. In FastAPI, we define endpoints using decorators such as `@app.get()`, `@app.post()`, `@app.put()`, and `@app.delete()`. Pydantic models are used for request and response schemas. FastAPI also provides dependency injection through `Depends()`, which is useful for database connections, authentication, and reusable logic.

### Hinglish Answer

> FastAPI Python ka modern web framework hai jo APIs build karne ke liye use hota hai. Ye ASGI based hai aur asynchronous programming support karta hai. Pydantic ka use request aur response data validation ke liye hota hai. FastAPI automatically Swagger UI aur ReDoc ke through API documentation provide karta hai. Hum `GET`, `POST`, `PUT`, `PATCH`, aur `DELETE` jaise HTTP methods ke endpoints bana sakte hain. `Depends()` ke through dependency injection bhi milta hai, jo database, authentication aur reusable logic ke liye useful hai.

---

# ⭐ Last-Minute FastAPI Revision

```text
FastAPI
│
├── HTTP Methods
│   ├── GET      → Read
│   ├── POST     → Create
│   ├── PUT      → Complete update
│   ├── PATCH    → Partial update
│   └── DELETE   → Delete
│
├── Parameters
│   ├── Path Parameter
│   ├── Query Parameter
│   └── Request Body
│
├── Pydantic
│   ├── BaseModel
│   ├── Field
│   ├── field_validator
│   ├── model_validator
│   ├── computed_field
│   └── Nested Models
│
├── Response
│   ├── response_model
│   ├── JSONResponse
│   └── Status Codes
│
├── Async
│   ├── async def
│   ├── await
│   └── ASGI
│
├── Dependencies
│   └── Depends()
│
├── Security
│   ├── Authentication
│   ├── Authorization
│   ├── JWT
│   └── OAuth2
│
├── Documentation
│   ├── Swagger → /docs
│   ├── ReDoc → /redoc
│   └── OpenAPI → /openapi.json
│
└── Architecture
    ├── Router
    ├── Service
    ├── Repository
    └── Database
```

# Top 10 Questions You Must Prepare

1. What is FastAPI?
2. FastAPI vs Flask?
3. Why is FastAPI fast?
4. What is Pydantic?
5. What is request body?
6. Path parameter vs query parameter?
7. PUT vs PATCH?
8. What is dependency injection and `Depends()`?
9. What is `async/await` and ASGI?
10. How would you design a FastAPI backend for an AI/RAG application?

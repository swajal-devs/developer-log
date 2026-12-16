# 🔐 FastAPI JWT Authentication
A beginner-friendly authentication project built using **FastAPI** and **JSON Web Tokens (JWT)**. This project demonstrates how to generate, verify, and use JWT tokens to authenticate users and provide protected API endpoints.

## 🚀 Features
- **User Login:** Authenticates users using username and ID number.
- **JWT Token Generation:** Generates a JWT token after successful authentication.
- **Token Expiration:** Tokens automatically expire after 5 minutes.
- **Token Verification:** Validates JWT tokens using a secret key and HS256 algorithm.
- **Protected Endpoint:** Allows access to `/data` only when a valid token is provided.
- **Error Handling:** Returns HTTP 401 Unauthorized for invalid credentials or tokens.

## 🔑 API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/login` | Authenticate user and generate JWT |
| GET | `/data` | Access protected data using JWT |

## 🧪 Testing the API

### 1. Login
**Endpoint:** `POST /login`
Parameters:
```text
username = admin
id_no = 1234

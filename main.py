from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from auth import create_access_token, get_current_user
from rbac import require_role
from refresh import create_refresh_token, store_refresh_token, verify_refresh_token

app = FastAPI()

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    username = form.username
    password = form.password

     # Pretend validation
    if password != "password123":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    user_id = username
    email = "janeiro.meosa@gmail.com"
    role = "student"

    token = create_access_token(user_id, role, email)

    refresh_token = create_refresh_token()
    store_refresh_token(refresh_token, user_id)

    return {
        "access_token": token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@app.post("/refresh")
def refresh(refresh_token: str):
    user_id = verify_refresh_token(refresh_token)
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    
    access_token = create_access_token(user_id, "student", "email@domain.com")
    return {"access_token": access_token}

@app.get("/protected")
def protected(user = Depends(get_current_user)):
    return {
        "message": "Access granted",
        "user_id": user["sub"],
        "email": user["email"],
        "role": user["role"]
    }

@app.get("/admin")
def admin_panel(user=Depends(require_role("admin"))):
    return {"message": "Admin panel", "user": user}

@app.get("/parent")
def parent_panel(user=Depends(require_role("parent"))):
    return {"message": "Parent panel", "user": user}

@app.get("/student")
def student_panel(user=Depends(require_role("student"))):
    return {"message": "Student panel", "user": user}
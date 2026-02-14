from auth import get_current_user
from fastapi import FastAPI, Depends, HTTPException, status

ROLE_HIERARCHY = {
    "admin": 3,
    "parent": 2,
    "child": 1
}

def require_role(required_role: str):
    def role_checker(user = Depends(get_current_user)):
        user_role = user.get("role")

        if ROLE_HIERARCHY.get(user_role, 0) < ROLE_HIERARCHY.get(required_role, 0):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return user
    return role_checker

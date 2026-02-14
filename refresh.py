import secrets
from fastapi import Response, Cookie

refresh_token_store = {}

def create_refresh_token():
    return secrets.token_urlsafe(64)

def store_refresh_token(refresh_token: str, user_id: str):
    refresh_token_store[refresh_token] = user_id

def verify_refresh_token(refresh_token: str):
    return refresh_token_store.get(refresh_token)
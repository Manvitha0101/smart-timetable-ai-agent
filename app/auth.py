from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from google_auth_oauthlib.flow import Flow
import os

router = APIRouter()

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

CLIENT_SECRETS_FILE = "app/credentials.json"
SCOPES = ["https://www.googleapis.com/auth/calendar"]

flow = None
credentials = None  # Global credentials


@router.get("/auth/login")
def login():
    global flow

    flow = Flow.from_client_secrets_file(
        CLIENT_SECRETS_FILE,
        scopes=SCOPES,
        redirect_uri="http://localhost:8000/auth/callback",
    )

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
    )

    return RedirectResponse(authorization_url)


@router.get("/auth/callback")
def callback(request: Request):
    global flow
    global credentials

    code = request.query_params.get("code")

    if not code:
        return {"error": "No code received"}

    flow.fetch_token(code=code)

    credentials = flow.credentials  # Update global credentials

    return {
        "message": "Authentication successful"
    }
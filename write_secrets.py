"""Streamlit reads its sign-in settings from this file only, so it is written from the environment at every start."""

import json
import os
from pathlib import Path

SECRETS = Path(".streamlit/secrets.toml")
OWNER_ONLY = 0o600

settings = {
    "redirect_uri": os.environ["APP_URL"] + "/oauth2callback",
    "cookie_secret": os.environ["SESSION_SECRET"],
    "client_id": os.environ["KEYCLOAK_CLIENT_ID"],
    "client_secret": os.environ["KEYCLOAK_CLIENT_SECRET"],
    "server_metadata_url": os.environ["KEYCLOAK_ISSUER_URL"] + "/.well-known/openid-configuration",
}
SECRETS.parent.mkdir(exist_ok=True)
SECRETS.touch(OWNER_ONLY)
# A JSON string is a TOML string too.
SECRETS.write_text("[auth]\n" + "".join(f"{name} = {json.dumps(value)}\n" for name, value in settings.items()))

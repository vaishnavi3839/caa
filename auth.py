from authlib.integrations.starlette_client import OAuth
import os

oauth = OAuth()
google = None

def get_google_oauth():
    return oauth.register(
        name="google",
        client_id=os.getenv("GOOGLE_CLIENT_ID"),
        client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
        server_metadata_url=os.getenv("GOOGLE_DISCOVERY_URL"),
        client_kwargs={"scope": "openid email profile"},
        redirect_uri=os.getenv("GOOGLE_REDIRECT_URI") 
    )

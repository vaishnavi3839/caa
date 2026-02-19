from pymongo import MongoClient
from fastapi.responses import RedirectResponse
import certifi
import os
from fastapi import Request
from fastapi.responses import JSONResponse
from auth import get_google_oauth

def connect_to_mongo():
    uri = os.getenv("MONGO_URI")
    db_name = os.getenv("MONGO_DB")
    collection_name = os.getenv("MONGO_COLLECTION")

    client = MongoClient(uri, tlsCAFile=certifi.where())
    db = client[db_name]
    return db[collection_name]

async def process_google_callback(request: Request, collection):
    google = get_google_oauth()
    try:
        print("Inside process_google_callback")

        token = await google.authorize_access_token(request)

        userinfo_url = os.getenv("GOOGLE_USERINFO_URL")
        resp = await google.get(userinfo_url, token=token)
        user_info = resp.json()

        print("Google user info:", user_info)

        user = collection.find_one({"Email": user_info["email"]})
        if not user:
            return JSONResponse(status_code=403, content={"message": "Access denied. User not registered."})

        request.session["user"] = user_info
        return RedirectResponse(url="file:///C:/Users/Vaishnavi/Desktop/caa/index.html", status_code=302)

    except Exception as e:
        print("Exception during Google auth:", str(e))
        return JSONResponse(status_code=500, content={"message": f"Internal Server Error: {str(e)}"})



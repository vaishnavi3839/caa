from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from pymongo import MongoClient
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import os

app = FastAPI()

# Allow CORS for frontend testing if needed (optional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust to your frontend origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect to MongoDB Atlas
client = MongoClient(
    "mongodb+srv://CAA_admin:upKjQ796CnrYEqnZ@caa.xymrtkk.mongodb.net/?retryWrites=true&w=majority&appName=CAA"
)
db = client["enquiry"]
enquiries = db["enquiry"]

@app.post("/enquiry")
async def save_enquiry(
    enq_date: Optional[str] = Form(None),
    weight: Optional[str] = Form(None),
    height: Optional[str] = Form(None),
    full_name: Optional[str] = Form(None),
    email: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    dob: Optional[str] = Form(None),
    qualification: Optional[str] = Form(None),
    address: Optional[str] = Form(None),
    parent_name: Optional[str] = Form(None),
    parent_phone: Optional[str] = Form(None),
    tele_caller: Optional[str] = Form(None),
    counseling: Optional[str] = Form(None),
    course: Optional[list[str]] = Form([]),
    preferred_date: Optional[str] = Form(None),
    branch: Optional[str] = Form(None),
    fees_commitment: Optional[list[str]] = Form([]),
    fees_amount: Optional[str] = Form(""),
    other_commitments: Optional[str] = Form(""),
    passport: Optional[list[str]] = Form([]),
    prior_exp: Optional[list[str]] = Form([]),
    academy: Optional[str] = Form(""),
    source: Optional[list[str]] = Form([]),
    source_other: Optional[str] = Form(""),
    additional: Optional[str] = Form("")
):
    enquiry = {
        "enq_date": enq_date,
        "weight": weight,
        "height": height,
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "dob": dob,
        "qualification": qualification,
        "address": address,
        "parent_name": parent_name,
        "parent_phone": parent_phone,
        "tele_caller": tele_caller,
        "counseling": counseling,
        "course": course,
        "preferred_date": preferred_date,
        "branch": branch,
        "fees_commitment": fees_commitment,
        "fees_amount": fees_amount,
        "other_commitments": other_commitments,
        "passport": passport,
        "prior_exp": prior_exp,
        "academy": academy,
        "source": source,
        "source_other": source_other,
        "additional": additional,
    }
    enquiries.insert_one(enquiry)
    return RedirectResponse(url="/thankyou", status_code=303)

@app.get("/thankyou", response_class=HTMLResponse)
async def thank_you():
    file_path = os.path.join(os.path.dirname(__file__), "thankyou.html")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            html = f.read()
        return HTMLResponse(content=html, status_code=200)
    except FileNotFoundError:
        return HTMLResponse(
            content="<h1>Thank you! Your enquiry has been submitted successfully.</h1>",
            status_code=200,
        )

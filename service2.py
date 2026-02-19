from flask import Flask, request, redirect, render_template
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB (adjust URI as needed)
client = MongoClient("mongodb+srv://CAA_admin:upKjQ796CnrYEqnZ@caa.xymrtkk.mongodb.net/")
db = client["enquiry"]
collection = db["enquiry"]

@app.route('/enquiry', methods=['POST'])
def enquiry():
    data = {
        "enqDate": request.form.get('enq-date'),
        "weight": request.form.get('weight'),
        "height": request.form.get('height'),
        "fullName": request.form.get('full-name'),
        "email": request.form.get('email'),
        "phone": request.form.get('phone'),
        "dob": request.form.get('dob'),
        "qualification": request.form.get('qualification'),
        "address": request.form.get('address'),
        "parentName": request.form.get('parent-name'),
        "parentPhone": request.form.get('parent-phone'),
        "teleCaller": request.form.get('tele-caller'),
        "counseling": request.form.get('counseling'),
        "course": request.form.getlist('course'),
        "preferredDate": request.form.get('preferred-date'),
        "branch": request.form.get('branch'),
        "feesCommitment": request.form.getlist('fees-commitment'),
        "feesAmount": request.form.get('fees-amount'),
        "otherCommitments": request.form.get('other-commitments'),
        "passport": request.form.getlist('passport'),
        "priorExp": request.form.getlist('prior-exp'),
        "academy": request.form.get('academy'),
        "source": request.form.getlist('source'),
        "sourceOther": request.form.get('source-other'),
        "additional": request.form.get('additional')
    }
    collection.insert_one(data)
    return redirect('/thankyou.html')

# Serve static files (like your HTML pages, css, js)
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)


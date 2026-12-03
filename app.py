import os
from pymongo import MongoClient
from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, url_for

load_dotenv()
app = Flask(__name__,template_folder="frontend")
client = MongoClient(os.getenv("MONGO_URI"))
db = client["contact_db"]
contact = db["contacts"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit",methods=["POST"])
def submit():
    name = request.form["name"]
    gmail = request.form["gmail"]

    
    contact.insert_one({
    "name":name,
    "gmail":gmail
    })

    print("Name :",name)
    print("Gmail :", gmail)
    print("Data Inserted Succesfully")
    return redirect(url_for("result"))

@app.route("/result")
def result():
    contacts_data = list(contact.find({},{"_id":0}))
    return render_template("result.html",contact=contacts_data)

if __name__ == "__main__":
    client.admin.command("ping")
    print("api running on port: 5000")
    app.run(host="127.0.0.1",port=5000,debug=True)
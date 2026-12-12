from flask import Flask, render_template, request, redirect,url_for, flash,session
import os
from dotenv import load_dotenv

load_dotenv()

app=Flask(__name__)
app.config["SECRETE_KEY"]=os.getenv("SECRETE_KEY")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER,exist_ok=True)

@app.route("/upload", methods=['GET','POST'])
def upload():
    if request.method == "POST":
        file=request.files.get("file")
        if not file:
            return "Please select a file !"
        if file.filename=="":
            return "Please select a file !"
        file.save(
            os.path.join(UPLOAD_FOLDER,file.filename)
        )
        return "file uploaded successfully !"
    return render_template("upload.html")

        

@app.route("/login")
def login():
    session["username"]= "Bharath"
    return "Login successful !"

@app.route("/dashboard")
def dashboard():
    username=session.get("username")
    if not username:
        return "Please login First !"
    return f"Welcome, {username}"

@app.route("/logout")
def logout():
    session.pop("username",None)
    return "Session logged out !"

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"),404

@app.errorhandler(500)
def internal_server(error):
    return render_template("500.html"),500

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact",methods=["GET","POST"])
def contact():
    name=""
    email=""
    age=""
    if request.method=='POST':
        name=request.form.get("name","").strip()
        email=request.form.get("email","").strip()
        age=request.form.get("age",).strip()
        if not name:
            flash("Name is Required !", "danger")
            return redirect(url_for("contact"))
        if not email:
            flash("email is Required !", "danger")
            return redirect(url_for("contact"))
        if not age:
            flash("Age is Required !", "danger")
            return redirect(url_for("contact"))
        if not age.isdigit():
            return("Age must be a number")
        age=int(age)
        flash("Registration successful !","success")
    return render_template("contact.html")

@app.route("/Registration successful")
def success():
    return("successfully Registered")

@app.route("/search")
def search():
    query=request.args.get("query")
    return f"you searched for : {query}"

if __name__==("__main__"):
    app.run(debug=True)
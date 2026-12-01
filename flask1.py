from flask import Flask,render_template,redirect,url_for,request,session,flash
from datetime import timedelta
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)
app.secret_key="hello"
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///users.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
app.permanent_session_lifetime=timedelta(minutes=5)

#@app.route('/')
#def index():
  #return "This is my first flask app"

db=SQLAlchemy(app)
class users(db.Model):
    _id=db.Column("id",db.Integer,primary_key=True)
    name=db.Column(db.String(100))
    email=db.Column(db.String(100))

    def __init__(self,name,email):
        self.name=name
        self.email=email

@app.route('/')
def home():
  return render_template('index.html')


@app.route('/login',methods=["POST","GET"])
def login():
    if request.method=="POST":
        session.permanent=True
        user=request.form['username']
        session['user']=user
        flash("Login Succesfull")
        return redirect(url_for('user'))
    else:
        if "user" in session:
            flash("already logged in")
            return redirect(url_for('user'))
        return render_template('login.html')

@app.route("/user",methods=["POST","GET"])
def user():
   email=None
   if "user" in session:
      user=session["user"]
      if request.method=="POST":
          email=request.form["email"]
          session["email"]=email
          flash("email was saved")
      else:
         if "email" in session:
             email=session["email"]
      
      return render_template("user.html",email=email)
   else:
      flash("You're not logged in")
      return redirect(url_for("login"))
@app.route("/logout")
def logout():
      if "user" in session:
          user=session["user"]
          flash (f"You have been logged out! {user}","info")
          session.pop("user",None)
          session.pop("email",None)
          return redirect(url_for("login"))

if __name__=='__main__':
  with app.app_context():
    db.create_all()
  
  app.run(host='0.0.0.0',debug=True)
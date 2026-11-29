from flask import Flask,render_template,redirect,url_for,request,session,flash
from datetime import timedelta


app=Flask(__name__)
app.secret_key="hello"
app.permanent_session_lifetime=timedelta(minutes=5)

#@app.route('/')
#def index():
  #return "This is my first flask app"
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

@app.route("/user")
def user():
   if "user" in session:
      user=session["user"]
      return render_template("user.html")
   else:
      flash("You're not logged in")
      return redirect(url_for("login"))
@app.route("/logout")
def logout():
      if "user" in session:
          user=session["user"]
          flash (f"You have been logged out! {user}","info")
          session.pop("user",None)
          return redirect(url_for("login"))

if __name__=='__main__':
  
  app.run(host='0.0.0.0',debug=True)
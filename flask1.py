
from flask import Flask,redirect,url_for,render_template


app=Flask(__name__)

#@app.route('/')
#def index():
  #return "This is my first flask app"
@app.route('/user')
def user():
  return render_template('index.html',content="Testing")


#@app.route('/admin')
#def admin():
    #return redirect(url_for('index'))

if __name__=='__main__':
  
  app.run(host='0.0.0.0',debug=True)
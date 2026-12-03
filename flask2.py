from flask import Flask,render_template
from flask3 import second

app = Flask(__name__)
app.register_blueprint(second,url_prefix="/admin")

#http://localhost:5000/ 
@app.route('/')
def test():
    return "<h1>Test</h1>"



if __name__=="__main__":
    app.run(debug=True)
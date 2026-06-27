from flask import Flask
from flask import url_for,render_template,redirect,request,session
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail,Message
import os
from dotenv import load_dotenv

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']= "sqlite:///uers.db"
app.config['MAIL_SERVER']="smtp.gmail.com"
app.config['MAIL_PORT']=588
app.config['MAIL_USE_TLS']=True
app.config['MAIL_USERNAME']=os.environ.get("MAIL_USERNAME")
app.config['MAIL_PASSWORD']=os.environ.get("MAIL_PASSWORD")
mail = Mail(app)
db=SQLAlchemy(app)

class User(db.Model):
    id =db.Column(db.Integer,primary_key=True)
    username= db.Column(db.String(100),nullable=False)
    password=db.Column(db.String(100),nullable=False)

@app.route("/")
def home():
  return  render_template("index.html")

@app.route("/form",methods=['POST'])
def details():
    username = request.form['username']
    password=request.form['password']
    new_user = User(username=username,password=password)
    db.session.add(new_user)
    db.session.commit()
    return ("Done")

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
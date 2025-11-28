from flask import Flask, render_template, request
import requests
import smtplib
import os
from dotenv import load_dotenv
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Email


load_dotenv()

app = Flask("__name__")
app.secret_key = os.getenv('SECRET_KEY')

myEmail = os.getenv("MY_EMAIL")
myPassword = os.getenv("MY_PASSWORD")


class LoginForm(FlaskForm):
    email = StringField(label='Email', validators=[DataRequired(), Email(message="Enter valid Email Id :")])
    password = PasswordField(label='Password', validators=[DataRequired()])
    submit = SubmitField(label="Log In")


@app.route('/')
def all_post():   
    api_url = 'https://api.npoint.io/674f5423f73deab1e9a7'
    response = requests.get(url=api_url)
    data = response.json()
    return render_template('blog/index.html', data=data, title="suttiNot | All Blog")

@app.route('/about')
def about_page():
    return render_template('blog/about.html', title="suttiNot | About")

@app.route('/contact', methods=["GET","POST"])
def contact_page():
    if request.method == "POST":
        data = request.form
        send_email(data["name"], data["email"], data["mnumber"], data["message"])
        return render_template('blog/contact.html',msg_sent = True)
    return render_template('blog/contact.html', title="suttiNot | Contact")

@app.route('/<int:id>')
def single_post(id):
    api_url = 'https://api.npoint.io/674f5423f73deab1e9a7'
    response = requests.get(url=api_url)
    posts = response.json()
    
    select_post = None
    for post in posts:
        if post["id"] == id:
            select_post = post
            break  

    if not select_post:
        return "<h1>Page Not Found</h1>", 404
    
    return render_template('blog/single_post.html', post=select_post, title=f"suttiNot | {select_post['title']}")


def send_email(name, email, mnumber, message):
    email_message = f"Subject : New Message COmes \n\n : Name :{name} \nEmail :{email}\nMobile Number :{mnumber}\nMessage :{message}"
    with smtplib.SMTP('smtp.gmail.com', 587) as connection:
        connection.starttls()
        connection.login(myEmail, myPassword)
        connection.sendmail(from_addr=myEmail, to_addrs=email, msg=email_message)
    
@app.route('/form-entry', methods=["POST"])
def receiveData():
    data = request.form
    send_email(data['name'], data["email"], data["mnumber"], data["message"])
    return "<h1> The Message is Successfully sent to the Your email id </h1>"  


@app.route("/login", methods=["GET", "POST"])
def loginPage():
    login_form = LoginForm()
    if login_form.validate_on_submit():
        if login_form.email.data == "admin@gmail.com" and login_form.password.data == "123456":
            return "<h2> The Admin Login Success  </h2>"
        else:
            return "<h2> The Error </h2>"
    return render_template('blog/login.html', form=login_form)

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length
from flask_bootstrap import Bootstrap5
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
bootstrap = Bootstrap5(app)
login_mail = os.getenv("EMAIL")
login_pass = os.getenv("PASSWORD")


class MyForm(FlaskForm):
    email = StringField(label='Email', validators=[DataRequired(), Email()])
    password = PasswordField(label="Password", validators=[DataRequired(), Length(min=8)])
    submit = SubmitField("Log in")


app.secret_key = "some secret string"


@app.route("/")
def home():
    return render_template('index.html')


@app.route("/login", methods=['GET', 'POST'])
def login():
    my_form = MyForm()
    if my_form.validate_on_submit():
        if my_form.email.data == login_mail and my_form.password.data == login_pass:
            return render_template("success.html")
        else:
            return render_template("denied.html")
    else:
        return render_template("login.html", form=my_form)


if __name__ == '__main__':
    app.run(debug=True)

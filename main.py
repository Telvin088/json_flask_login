from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)


@app.route('/signup')
def signup():
    if request.form == "POST":
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirmPassword']

        if not username or not email or not password or not confirm_password:
            print("Missing value!")

@app.route('/')
def home():
    return render_template("login.html")

if __name__ == '__main__':
  app.run(debug=True, host='0.0.0.0', port=5000)

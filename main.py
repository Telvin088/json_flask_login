import json
import os
from flask import Flask, redirect, render_template, request, url_for, flash

app = Flask(__name__)

class Person:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password

    def __str__(self):
        return f"Username: {self.username}\nEmail: {self.email}\nPassword: {self.password}"


    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "password": self.password
        }


@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']

        if not email or not password:
            flash("All fields must be filled!")
            return redirect(url_for("login"))

        file_name = 'data.json'

        # if no data found
        if not os.path.exists(file_name):
            print("No users found")
            return redirect(url_for("login"))

        # load users
        with open(file_name, 'r') as file:
            users = json.load(file)

        for user in users:
            if user["email"] == email and user["password"] == password:
                print("Login successful")
                return redirect(url_for("home"))
            
    return render_template("login.html")

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirmPassword']

        if not username or not email or not password or not confirm_password:
            print("Missing value!")
            return redirect(url_for('signup'))

        if password != confirm_password:
            print("Passwords do not match!")

        new_user = {
            "user_name": username,
            "user_email": email,
            "user_password": password
        }

        for index, (key, value) in enumerate(new_user.items()):
            print(f"{index}. {key}: {value}")

        
                
        # create an instance
        person = Person(username, email, password)
        # debug
        # print(person)

        file_name = "data.json"

        # load existing users
        if os.path.exists(file_name):
            with open(file_name, 'r') as file:
                data = json.load(file)
        else:
            data = []
        
        # append person instance to file
        data.append(person.to_dict())

        # save back to json file
        with open(file_name, 'w') as file:
            json.dump(data, file, indent=2)

        return redirect(url_for("login"))
            
    return render_template("signup.html")

@app.route('/home')
def home():
    return render_template("home.html")

if __name__ == '__main__':
  app.run(debug=True, host='0.0.0.0', port=5000)

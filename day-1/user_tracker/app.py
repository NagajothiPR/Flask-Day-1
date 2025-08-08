from flask import Flask

app = Flask(__name__)

# Welcome user route
@app.route('/user/<name>')
def welcome_user(name):
    print(f"[LOG] Accessed /user/{name}")
    return f"<h2>Welcome, {name.title()}!</h2><hr>"

# User + city route
@app.route('/user/<name>/location/<city>')
def user_location(name, city):
    print(f"[LOG] Accessed /user/{name}/location/{city}")
    return f"<h3>Hi {name.title()}, how is {city.title()}?</h3><hr>"

if __name__ == '__main__':
    app.run(debug=True)

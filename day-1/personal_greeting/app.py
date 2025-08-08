from flask import Flask

app = Flask(__name__)

# Simple hello route
@app.route('/hello/<name>')
def hello(name):
    return f"<h1>Hello, {name}!</h1><hr>"

# Time-based greeting route
@app.route('/greet/<name>/<time>')
def greet(name, time):
    time = time.lower()
    if time == 'morning':
        greeting = "Good Morning"
    elif time == 'afternoon':
        greeting = "Good Afternoon"
    elif time == 'evening':
        greeting = "Good Evening"
    elif time == 'night':
        greeting = "Good Night"
    else:
        greeting = "Hello"

    return f"<h2>{greeting}, {name}!</h2><hr>"

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask
from datetime import datetime

app = Flask(__name__)

# Home route – Open or Closed based on time
@app.route('/')
def status():
    now = datetime.now()
    hour = now.hour
    if 9 <= hour < 18:
        return "<h1>We are <b>Open!</b></h1><hr><p>Business hours: 9 AM to 6 PM</p>"
    else:
        return "<h1>Sorry, we are <b>Closed.</b></h1><hr><p>Visit us between 9 AM and 6 PM</p>"

# Contact route
@app.route('/contact')
def contact():
    return """
    <h2>Contact Us</h2>
    <p><b>Email:</b> support@example.com</p>
    <p><b>Phone:</b> +91-12345-67890</p>
    <hr>
    <p>We usually reply within 1 working day.</p>
    """

if __name__ == '__main__':
    app.run(debug=True)

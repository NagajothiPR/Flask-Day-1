from flask import Flask
import random

app = Flask(__name__)

# List of motivational messages
messages = [
    "Believe in yourself and all that you are.",
    "Every day is a second chance.",
    "Push yourself, because no one else is going to do it for you.",
    "Success doesn’t just find you. You have to go out and get it.",
    "Dream it. Wish it. Do it.",
    "Don’t watch the clock; do what it does. Keep going.",
    "Great things never come from comfort zones."
]

# Route for random message
@app.route('/message')
def random_message():
    message = random.choice(messages)
    return f"""
    <div style="background:#f0f8ff;padding:20px;border-radius:10px;">
        <h2 style="color:darkgreen;">Motivational Message</h2>
        <p style="font-size:20px;">{message}</p>
        <hr>
    </div>
    """

# Route for message by index
@app.route('/message/<int:index>')
def message_by_index(index):
    if 0 <= index < len(messages):
        message = messages[index]
    else:
        message = "Invalid index. Try a number from 0 to 6."
    return f"""
    <div style="background:#fff0f5;padding:20px;border-radius:10px;">
        <h2 style="color:purple;">Selected Message</h2>
        <p style="font-size:20px;">{message}</p>
        <hr>
    </div>
    """

if __name__ == '__main__':
    app.run(debug=True)

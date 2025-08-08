from flask import Flask
from datetime import datetime

app = Flask(__name__)

# Dictionary of quotes
quotes = {
    'monday': "Start your week with purpose!",
    'tuesday': "Keep pushing, you're doing great!",
    'wednesday': "Halfway there – stay strong!",
    'thursday': "One more day to go. Keep going!",
    'friday': "Finish strong!",
    'saturday': "Relax and recharge.",
    'sunday': "Prepare and plan for greatness!"
}

# Home route – show today's quote
@app.route('/')
def today_quote():
    day = datetime.now().strftime('%A').lower()
    quote = quotes.get(day, "No quote available.")
    return f"""
    <h2 style="color: teal;">Quote for {day.title()}</h2>
    <p style="font-size: 18px;">{quote}</p>
    <hr>
    """

# Specific day quote
@app.route('/quote/<day>')
def quote_for_day(day):
    quote = quotes.get(day.lower(), "Invalid day. Try: monday, tuesday, ...")
    return f"""
    <h2 style="color: purple;">Quote for {day.title()}</h2>
    <p style="font-size: 18px;">{quote}</p>
    <hr>
    """

if __name__ == '__main__':
    app.run(debug=True)

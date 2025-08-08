from flask import Flask

app = Flask(__name__)

# Home route – usage instructions
@app.route('/')
def info():
    return """
    <h2>BMI Calculator</h2>
    <p>Use this format to calculate BMI:</p>
    <p><b>/bmi/weight_in_kg/height_in_cm</b></p>
    <p>Example: <a href='/bmi/70/170'>/bmi/70/170</a></p>
    <hr>
    """

# BMI calculation route
@app.route('/bmi/<int:weight>/<int:height>')
def bmi(weight, height):
    height_m = height / 100
    bmi_value = weight / (height_m ** 2)
    bmi_value = round(bmi_value, 2)

    # Categorize BMI
    if bmi_value < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi_value < 25:
        category = "Normal weight"
    elif 25 <= bmi_value < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return f"""
    <h2>BMI Calculator</h2>
    <p><b>Weight:</b> {weight} kg</p>
    <p><b>Height:</b> {height} cm</p>
    <p><b>BMI:</b> {bmi_value}</p>
    <p><b>Category:</b> {category}</p>
    <hr>
    """

if __name__ == '__main__':
    app.run(debug=True)

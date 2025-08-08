from flask import Flask

app = Flask(__name__)

# Profile page
@app.route('/portfolio/<name>')
def profile(name):
    return f"""
    <h1>{name.title()}'s Portfolio</h1>
    <p><b>Profession:</b> Web Developer</p>
    <p><b>Email:</b> {name.lower()}@example.com</p>
    <p><a href='/portfolio/{name}/skills'>View Skills</a></p>
    <p><a href='/portfolio/{name}/projects'>View Projects</a></p>
    <hr>
    """

# Skills page
@app.route('/portfolio/<name>/skills')
def skills(name):
    skill_list = ['Python', 'Flask', 'HTML', 'CSS', 'SQL']
    skill_html = "".join(f"<li>{skill}</li>" for skill in skill_list)
    return f"""
    <h2>{name.title()}'s Skills</h2>
    <ul>{skill_html}</ul>
    <hr>
    """

# Projects page
@app.route('/portfolio/<name>/projects')
def projects(name):
    return f"""
    <h2>{name.title()}'s Projects</h2>
    <table border="1" cellpadding="5">
        <tr><th>Project Name</th><th>Description</th></tr>
        <tr><td>Blog Website</td><td>Personal blogging system using Flask</td></tr>
        <tr><td>Task Manager</td><td>To-do list app with user login</td></tr>
        <tr><td>Weather App</td><td>Displays weather using OpenWeather API</td></tr>
    </table>
    <hr>
    """

if __name__ == '__main__':
    app.run(debug=True)

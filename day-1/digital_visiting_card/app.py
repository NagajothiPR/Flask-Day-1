from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Digital Visiting Card</h1>
    <p><b>Name:</b> Nagajothi</p>
    <p><b>Profession:</b> Software Developer</p>
    <p><b>Contact:</b> nagajothi@example.com | +91-98765-43210</p>
    <hr>
    <p>Visit <a href='/about'>About</a> or try /skills/yourname</p>
    """

@app.route('/about')
def about():
    return """
    <h2>About Me</h2>
    <p>I am a passionate developer with a strong interest in web development and automation.</p>
    <hr>
    """

@app.route('/skills/<name>')
def skills(name):
    sample_skills = {
        'nagajothi': ['Python', 'Flask', 'SQL', 'HTML', 'CSS'],
        'arun': ['Java', 'Spring Boot', 'MySQL'],
        'divya': ['JavaScript', 'React', 'Node.js']
    }
    skills_list = sample_skills.get(name.lower(), ['Skill data not found.'])
    return f"<h2>Skills for {name.title()}</h2><ul>" + "".join(f"<li>{skill}</li>" for skill in skills_list) + "</ul><hr>"

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask

app = Flask(__name__)

# Home route – welcome and example
@app.route('/')
def index():
    return """
    <h2>Simple Text Banner Generator</h2>
    <p>Enter your banner text in the URL.</p>
    <p>Example: <a href="/banner/Hello">/banner/Hello</a></p>
    <p>Or customize size: <a href="/banner/Welcome/h3">/banner/Welcome/h3</a></p>
    <hr>
    """

# Banner route – default size h1
@app.route('/banner/<text>')
def banner(text):
    return f"<h1>{text}</h1><hr>"

# Banner route with size (h1 to h6)
@app.route('/banner/<text>/<size>')
def banner_with_size(text, size):
    size = size.lower()
    if size in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
        return f"<{size}>{text}</{size}><hr>"
    else:
        return f"<p>Invalid size '{size}'. Use h1 to h6.</p><hr>"

if __name__ == '__main__':
    app.run(debug=True)

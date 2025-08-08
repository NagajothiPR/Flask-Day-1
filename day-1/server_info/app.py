from flask import Flask, request
import os

app = Flask(__name__)

# Home route – system info
@app.route('/')
def system_info():
    host = request.host.split(':')[0]
    port = request.host.split(':')[1] if ':' in request.host else 'Unknown'
    debug_status = app.debug
    return f"""
    <h2>Server Info Dashboard</h2>
    <p><b>Host IP:</b> {host}</p>
    <p><b>Port:</b> {port}</p>
    <p><b>Environment:</b> {'Debug' if debug_status else 'Production'}</p>
    <hr>
    """

# Status route
@app.route('/status')
def status():
    if app.debug:
        return "<h3>Status: Running in Debug Mode</h3><hr>"
    else:
        return "<h3>Status: Running in Production Mode</h3><hr>"

if __name__ == '__main__':
    app.run(debug=True, port=8000)

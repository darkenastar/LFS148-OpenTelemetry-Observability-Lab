from flask import Flask, render_template, request, jsonify, redirect, url_for

import logging
import requests
import os

app = Flask(__name__)
logging.getLogger(__name__)
logging.basicConfig(format='%(levelname)s:%(name)s:%(module)s:%(message)s', level=logging.INFO)

# Set a default external API URL
# Override the default URL if an environment variable is set
app.config['BACKEND_URL'] = 'http://localhost:8080/todos/'
app.config['BACKEND_URL'] = os.getenv('BACKEND_URL', app.config['BACKEND_URL'])

@app.route('/')
def index():
    # The list page used to read the backend and only set `todos` on HTTP 200.
    # Any other status — or a backend that is not running — raised before the
    # template rendered, so the browser showed a Flask stack trace instead of
    # the failure. This route now always renders, and reports what happened.
    backend_url = app.config['BACKEND_URL']
    todos = []
    error = None

    try:
        response = requests.get(backend_url, timeout=3)
    except requests.RequestException:
        logging.exception("GET %s failed", backend_url)
        error = "The todo service is unreachable. Start the backend, then refresh."
        return render_template('index.html', todos=todos, error=error)

    logging.info("GET %s -> %s", backend_url, response.status_code)
    if response.status_code != 200:
        logging.warning("Backend error %s: %s", response.status_code, response.text)
        error = f"The todo service returned HTTP {response.status_code}."
        return render_template('index.html', todos=todos, error=error)

    try:
        parsed = response.json()
        if not isinstance(parsed, list):
            raise ValueError("todo list was not a JSON array")
        todos = parsed
    except ValueError:
        logging.exception("GET %s returned a body the page could not read", backend_url)
        error = "The todo service returned a response the page could not read."

    return render_template('index.html', todos=todos, error=error)

@app.route('/add', methods=['POST'])
def add():

    if request.method == 'POST':
        new_todo = request.form['todo']
        logging.info("POST  %s/todos/%s",app.config['BACKEND_URL'],new_todo)
        response = requests.post(app.config['BACKEND_URL']+new_todo)
    return redirect(url_for('index'))

@app.route('/delete', methods=['POST'])
def delete():

    if request.method == 'POST':
        delete_todo = request.form['todo']
        logging.info("POST  %s/todos/%s",app.config['BACKEND_URL'],delete_todo)
        print(delete_todo)
    response = requests.delete(app.config['BACKEND_URL']+delete_todo)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0')
    # app.run(debug=True) # doesn't work with auto instrumentation

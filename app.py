from flask import Flask, request, jsonify, redirect, render_template
from db import insert_url, get_url_by_code
from utils import generate_short_code

app = Flask(__name__)

# Frontend Route: Renders page (GET) and processes form submission (POST)
@app.route('/', methods=['GET', 'POST'])
def home():
    short_url = None
    if request.method == 'POST':
        original_url = request.form.get('url')
        if original_url:
            short_code = generate_short_code()
            insert_url(original_url, short_code)
            short_url = request.host_url + short_code
    
    return render_template('index.html', short_url=short_url)

# API Endpoint for external requests (JSON Payload)
@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()

    if not data or 'url' not in data:
        return jsonify({'error': 'Missing required field: url'}), 400

    original_url = data['url']
    short_code = generate_short_code()
    insert_url(original_url, short_code)

    return jsonify({
        'original_url': original_url,
        'short_code': short_code,
        'short_url': request.host_url + short_code
    }), 201

# Dynamic Redirect Route
@app.route('/<short_code>')
def redirect_to_url(short_code):
    url_record = get_url_by_code(short_code)

    if url_record:
        return redirect(url_record['original_url'])
    else:
        return jsonify({'error': 'Short URL not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
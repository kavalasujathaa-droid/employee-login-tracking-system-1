"""Local AI-assisted calculation API examples, not original project endpoints."""
from datetime import time
from flask import Flask, jsonify, request
app = Flask(__name__)

@app.get('/api/health')
def health():
    return jsonify(status='ok', service='ELTS example')

@app.post('/api/punctuality')
def punctuality():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error='JSON object required'), 400
    try:
        def parse(value):
            if not isinstance(value, str) or len(value) != 5 or value[2] != ':':
                raise ValueError
            return time(int(value[:2]), int(value[3:]))
        login = parse(data['first_login'])
        shift = parse(data['shift_start'])
    except (KeyError, ValueError, TypeError):
        return jsonify(error='Use HH:MM for first_login and shift_start'), 400
    return jsonify(is_late=login > shift)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)

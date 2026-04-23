import os
import sys
from datetime import datetime
from flask import Flask, jsonify, send_from_directory

# Static folder is populated by Dockerfile.combined.python (copies frontend build -> ./static)
app = Flask(__name__, static_folder='static', static_url_path='')

@app.route('/api/hello')
def hello():
    return jsonify({
        'message': 'Hello from AcadHost Python backend!',
        'time':    datetime.utcnow().isoformat() + 'Z',
        'runtime': f'Python {sys.version.split()[0]}',
    })

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_frontend(path):
    # Serve requested file if it exists, otherwise fall back to index.html (SPA routing)
    full_path = os.path.join(app.static_folder, path)
    if path and os.path.exists(full_path) and os.path.isfile(full_path):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

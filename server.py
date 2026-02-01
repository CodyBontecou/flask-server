from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api')
def api():
    return jsonify({"message": "Hello, World!", "status": "running"})

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    print("Starting server on http://localhost:3000")
    app.run(host='0.0.0.0', port=3000, debug=True)

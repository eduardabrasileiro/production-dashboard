from flask import Flask, request, jsonify, render_template
from stats import calculate_stats

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/stats', methods=['POST'])
def stats():
    file = request.files['file']
    data = file.read().decode('utf-8').splitlines()
    stats_result = calculate_stats(data)
    return jsonify(stats_result)

if __name__ == '__main__':
    app.run(debug=True)

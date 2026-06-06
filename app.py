from flask import Flask, render_template, request, jsonify
from summarizer import summarize

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def do_summarize():
    data = request.get_json(force=True)
    text = data.get('text', '')

    if not text.strip():
        return jsonify({'error': 'Empty text'}), 400

    summary = summarize(text)
    return jsonify({'summary': summary})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

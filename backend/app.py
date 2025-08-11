import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from openpyxl import Workbook, load_workbook
import datetime

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

EXCEL_FILE = 'evaluations.xlsx'

def init_excel():
    if not os.path.exists(EXCEL_FILE):
        wb = Workbook()
        ws = wb.active
        ws.append(['Name', 'ID', 'File Name', 'Summary', 'Feedback', 'Timestamp'])
        wb.save(EXCEL_FILE)

init_excel()

def call_deep_seek_api(summary_text):
    # Replace this mock function with your real API call when ready
    return "Mock feedback: Your summary is well written and concise."

@app.route('/evaluate', methods=['POST'])
def evaluate():
    name = request.form.get('name')
    user_id = request.form.get('id')
    summary = request.form.get('summary')
    file = request.files.get('file')

    if not (name and user_id and summary and file):
        return jsonify({'error': 'Please provide name, id, summary, and file.'}), 400

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    feedback = call_deep_seek_api(summary)

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    ws.append([name, user_id, filename, summary, feedback, timestamp])
    wb.save(EXCEL_FILE)

    return jsonify({'feedback': feedback})

if __name__ == '__main__':
    app.run(debug=True)

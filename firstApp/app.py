import os
import uuid
import pandas as pd
from flask import Flask, request, render_template, Response, send_from_directory, jsonify

app = Flask(__name__, template_folder='templates')


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'tizih' and password == 'password':
            return 'Success'
        else:
            return 'Failure'
        
        # return ""

@app.route('/file_upload', methods=['POST'])
def file_upload():
    file = request.files('file')

    if file.content_type == 'text/plain':
        return file.read().decode()
    elif file.content_type == 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' or file.content_type == 'application/vnd.ms.excel':
        df = pd.read_excel(file)
        return df.to_html()

    # return ""

@app.route('/convert_csv', methods=['POST'])
def convert_csv():
    file = request.files['files']

    df = pd.read_excel(file)

    response = Response(
        df.to_csv(),
        mimetype='text/csv',
        headers={
            'Content-Disposition': 'attachment: filename=result.csv'
        }
    )
    return response

@app.route('/convert_csv_two', methods=['POST'])
def convert_csv_two():
    file = request.files['file']

    df = pd.read_excel

    if os.path.exists('downloads'):
        os.makedirs('downloads')

    filename = f'{uuid.uuid4()}.csv'
    df.to_csv(os.path.join('downloads', filename))

    return render_template('download.html', filename=filename)

@app.route('/download')
def download(filename):
    return send_from_directory('downloads', filename, download_name='result.csv')

@app.route('/handle_post', methods=['POST'])
def handle_post():
    greeting = request.json['greeting']
    name = request.json['name']

    with open('file.txt', 'w') as f:
        f.write(f'{greeting}, {name}')

    return jsonify({'message': 'Successfully written'})


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)


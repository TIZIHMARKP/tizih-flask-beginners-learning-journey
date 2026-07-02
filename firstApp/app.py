import pandas as pd
from flask import Flask, request, render_template, redirect, url_for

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

    return ""



if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)


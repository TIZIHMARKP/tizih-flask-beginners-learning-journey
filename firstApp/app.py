from flask import Flask, render_template

app = Flask(__name__, template_folder='templates')


@app.route('/')
def index():
    myValue = 'Backend Dev'
    myResult = 10 + 20
    myList = [10, 20, 30, 40]

    return render_template('index.html', myValue = myValue, myResult = myResult, myList = myList)


@app.route('/other')
def other():
    return render_template('other.html')


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)


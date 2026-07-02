from flask import Flask, request, make_response

app = Flask(__name__)


@app.route('/')
def index():
    return "<h1>Hello Tizih</h1>"


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8082, debug=True)


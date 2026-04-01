from flask import Flask, make_response

app = Flask(__name__)


@app.route('/custom')
def custom_response():
    resp = make_response("Hello with header", 200)
    resp.headers['Custom-Header'] = 'custom-value'
    return resp


@app.route('/direct')
def direct_response():
    headers = {'X-Example' : 'DirectHeader'}
    return make_response("Direct response with header", 200, headers)

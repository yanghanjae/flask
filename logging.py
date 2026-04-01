from flask import Flask
import logging


app = Flask(__name__)


app.logger.setLevel(logging.DEBUG)


logging.basicConfig(filename='application.log',
                    level=logging.DEBUG,
                    format='%(asctime)s:%(levelname)s:%(message)s')


@app.route('/')
def home():
    app.logger.debug('Debug level log')
    app.logger.info('Info level log')
    app.logger.warning('Warning level log')
    app.logger.error('Error level log')
    app.logger.critical('Critical level log')
    return 'Hello, World!'


if __name__ == '__main__':
    app.run(debug=True)

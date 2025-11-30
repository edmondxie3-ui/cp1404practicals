from flask import Flask
from prac_01 import temperatures

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hello World :)</h1>'

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"

@app.route('/convert/<celsius>')
def convert(celsius):
    fahrenheit = convert_celsius(float(celsius))
    return f"{celsius} C = {fahrenheit} F"

def convert_celsius(celsius):
    fahrenheit = celsius * 9.0 / 5 + 32
    return fahrenheit

if __name__ == '__main__':
    app.run()
from flask import Flask
import datetime

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello world!"

@app.route("/time")
def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

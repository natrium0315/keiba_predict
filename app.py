<<<<<<< HEAD
from flask import Flask
app = Flask(__name__)

@app.route("/")
def index():
    return "Hello World!"
=======
from flask import Flask, render_template, request, session
import glob
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search", methods=["POST"])
def search():
    race_id = request.form.get("race_id", "")
    print(race_id)
    return render_template("result.html")


@app.route("/result/<race_id>")
def result(race_id):
    path = f"result/result.{race_id}.txt"
    data_lists = []
    data_buffer = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            data = line.split(":")
            if data[0] == "レース" and data_buffer:
                data_lists.append(data_buffer)
                data_buffer = [data[1:]]
            else:
                data_buffer.append(data[1:])
        if data_buffer:
            data_lists.append(data_buffer)
    ##dataを:で分割、レースtagで挟む

    return render_template("result.html", data_lists = data_lists)


@app.route("/history")
def history():
    files = glob.glob("result/result*.txt")
    races = []

    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            races.append({
                "race_id": os.path.basename(file).split(".")[1],
                "data": f.read()
            })

    return render_template("history.html", races = races)

>>>>>>> f67c01f (add html)

if __name__ == "__main__":
    app.run(debug=True)

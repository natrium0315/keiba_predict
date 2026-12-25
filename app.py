from flask import Flask, render_template, request, session
import glob
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/search")
def search():
    return render_template("search.html")


@app.route("/search", methods = ["POST"])
def search2():
    key = request.form.get("race_id")

    files = glob.glob("result/result*.txt")
    search_lists = []
    
    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            race_id = os.path.basename(file)
            if key in race_id:
                search_lists.append({
                    "race_id": os.path.basename(file).split(".")[1],
                    "data": f.read()
                })
    return render_template("history.html", races = search_lists)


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


@app.route("/arima")
def arima():
    path = f"result/arima.txt"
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

if __name__ == "__main__":
    app.run(debug=True)

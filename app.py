from flask import Flask, render_template

app = Flask(__name__)





@app.route('/' , methods=['GET'])
def hello():
    return render_template("index.html")




@app.route("/data_upload")
def feed_data():
    return render_template("data_form.html")


if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template

app = Flask(__name__)
app.config['DEBUG'] = True


@app.route('/')
def index():
    return render_template("index.html")

@app.route('/form')
def form():
    return render_template("form.hmtl")


@app.route('/thanks')
def thanks():
    v1 = "Bob"
    action = "dancing"
    return render_template("tynote.html", name=v1, verb=action)


if __name__ == '__main__':
    app.run()

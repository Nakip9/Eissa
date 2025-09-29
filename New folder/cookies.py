from flask import Flask, request, redirect, render_template, session, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == "POST":            
        USNAME = request.form["username"] 
        if USNAME.lower() == "ali":
            return render_template("show.html")
        else:
            return render_template("fail.html")

    return render_template("index.html")
        

@app.route("/show")    
def show():
    return "hi guys"

if __name__ in "__main__":
    app.run(debug=True, port=9000)
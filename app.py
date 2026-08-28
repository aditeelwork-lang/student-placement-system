from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        branch = request.form.get("branch")
        cgpa = request.form.get("cgpa")
        
        # Form processing logic will go here once PostgreSQL is connected
        print(f"Registered: {name}, {email}, {branch}, {cgpa}")
        
    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True)
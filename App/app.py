from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy user for demo (in practice, use a database)
VALID_USERNAME = "admin"
VALID_PASSWORD = "password123"

@app.route("/") # initial route
def index():
    return redirect(url_for('login'))

@app.route("/login", methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if request.form['username'] == VALID_USERNAME and request.form['password'] == VALID_PASSWORD:
            return redirect(url_for('dashboard'))
        error = 'Invalid credentials. Please try again.'
    return render_template('login.html', error=error)

@app.route("/dashboard")
def dashboard():
    return render_template('dashboard.html')


if __name__ == "__main__":
    app.run(debug=True)
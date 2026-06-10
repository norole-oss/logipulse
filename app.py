from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
# This secret key secures your user login sessions
app.secret_key = 'cozentus_devops_secret' 

# This is our mock user database for your presentation
USER_DB = {"admin@cozentus.com": "password123"}

# This function generates changing values every time the dashboard is refreshed
def generate_mock_logistics_data():
    return {
        "global_freight_flow": f"{random.randint(92, 99)}.{random.randint(10, 99)}%",
        "active_containers": random.randint(1420, 1500),
        "delayed_shipments": random.randint(1, 4),
        "edi_pipelines": "OPTIMAL",
        "shipments": [
            {"id": "CZ-9081", "origin": "Bhubaneswar", "dest": "Rotterdam", "status": "In Transit", "eta": "2 Days"},
            {"id": "CZ-4432", "origin": "Singapore", "dest": "Los Angeles", "status": "Customs Hold", "eta": "Delayed"},
            {"id": "CZ-1109", "origin": "Hamburg", "dest": "Mumbai", "status": "Departed Port", "eta": "6 Days"}
        ]
    }

# Rule 1: If someone visits your website, check if they are logged in.
@app.route('/')
def home():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

# Rule 2: Handle the Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        # Verify the credentials
        if email in USER_DB and USER_DB[email] == password:
            session['user'] = email
            return redirect(url_for('dashboard'))
        else:
            error = "ACCESS DENIED: Invalid Security Credentials."
    return render_template('login.html', error=error)

# Rule 3: Handle the Futuristic Dashboard Page
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    data = generate_mock_logistics_data()
    return render_template('dashboard.html', user=session['user'], metrics=data)

# Rule 4: Handle Logging Out
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    # Run the app on port 3000
    app.run(host='0.0.0.0', port=3000)
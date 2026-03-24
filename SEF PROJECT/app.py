from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary database
data_store = []

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# Submit request
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    problem = request.form['problem']
    amount = request.form['amount']

    # Simple AI logic
    if "hospital" in problem.lower() or "emergency" in problem.lower():
        priority = "HIGH PRIORITY"
    else:
        priority = "NORMAL"

    data_store.append({
        "name": name,
        "problem": problem,
        "amount": amount,
        "priority": priority
    })

    return f"""
    {name}, your request submitted successfully.<br>
    Priority: {priority}<br><br>
    <a href='/'>Go Back</a> |
    <a href='/login'>Admin Login</a>
    """

# Login page
@app.route('/login')
def login_page():
    return render_template('login.html')

# Login check
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username == "nmnsnithinsai" and password == "9347661675":
        return redirect(url_for('view_requests'))
    else:
        return "Invalid Login"

# View all requests (admin)
@app.route('/requests')
def view_requests():
    return render_template('requests.html', data=data_store)

# Run server
if __name__ == '__main__':
    app.run(debug=True)
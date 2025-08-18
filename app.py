# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

# This route serves the main survey page (index.html)
@app.route('/')
def index():
    return render_template('index.html')

# This is the updated submit function with the new logic!
@app.route('/submit', methods=['POST'])
def submit():
    # Get the answer from the 'time_spent' question in the form
    time_spent = request.form.get('time_spent')

    # Define which answers we consider "high usage"
    high_usage_categories = ['2-4h', '>4h']

    # --- THE DECISION LOGIC ---
    # If the user's answer is in our high usage list...
    if time_spent in high_usage_categories:
        # ...send them to the chaotic virus page!
        return render_template('virus.html')
    else:
        # ...otherwise, send them to the happy, encouraging page.
        return render_template('happy.html')

# This part runs the app
if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
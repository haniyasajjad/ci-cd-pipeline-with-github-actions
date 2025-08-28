from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """Render the login page as the default home page."""
    return render_template('login.html')

@app.route('/welcome')
def welcome():
    """Render the welcome page."""
    return render_template('welcome.html')

if __name__ == '__main__':
    app.run(debug=True)
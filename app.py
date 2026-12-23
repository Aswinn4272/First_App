from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():

    return render_template('home.html')


@app.route('/dashboard')
def dashboard():

    user = {
        "username": "Aswin",
        "role": "Admin",
        "active": True
    }

    skills = [
        "Python",
        "Flask",
        "Cybersecurity",
        "Networking"
    ]

    return render_template(
        'dashboard.html',
        user=user,
        skills=skills
    )


@app.route('/about')
def about():
    return render_template('about.html')  

@app.route('/index')
def index():
    user = {
            "username": "Aswin",
            "role": "Admin",
            "active": True
        }
    
    return render_template('index.html', user = user)

if __name__ == '__main__':
    app.run(debug=True)


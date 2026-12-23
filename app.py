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


if __name__ == '__main__':
    app.run(debug=True)


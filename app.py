from flask import Flask

# Create Flask application
app = Flask(__name__)

# Define a route
@app.route('/')
def home():
    return "Hello! Welcome to Flask Development."

@app.route('/about')
def about():
    return "This is About Page"

# Run application
if __name__ == '__main__':
    app.run(debug=True)



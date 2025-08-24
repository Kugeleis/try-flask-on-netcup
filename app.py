from flask import Flask
app = Flask(__name__)

@app.route('/')
def index():
    return "Flask is running on Netcup!"

# IMPORTANT: Remove or comment out the app.run() block for production
if __name__ == '__main__':
    app.run(debug=True)
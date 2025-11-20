from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "Server is running 24/7!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

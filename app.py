from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Laboratoriya işi №9 - PaaS modeli</h1>
    <p>Tələbə: Sama Maharramli</p>
    <p>Qrup: 651.23</p>
    <p>Bu tətbiq Render PaaS platformasında işləyir.</p>
    """

if __name__ == "__main__":
    app.run()

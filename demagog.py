from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return " скоро здесь будет написано про великого изобретателя спиннера Вильяма де Магога Спиннера"

if __name__ == '__main__':
    # host="0.0.0.0" — чтобы принимать запросы извне
    app.run(host="0.0.0.0", port=5000)
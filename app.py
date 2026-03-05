from flask import Flask
from voice_module.voice_handler import voice_bp

app = Flask(__name__, static_url_path='', static_folder='static')
app.register_blueprint(voice_bp)

@app.route('/')
def index():
    return "AI Medical Voice Bot is Running"

if __name__ == '__main__':
    app.run(debug=True)

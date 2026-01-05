from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate
from flask_mail import Mail
from config import Config
from models import DB
from routes import bp

app = Flask(__name__)
app.config.from_object(Config)

DB.init_app(app)
MIGRATE = Migrate(app, DB)
MAIL = Mail(app)
CORS(app)

app.register_blueprint(bp, url_prefix='/api')

@app.route('/')
def home():
    return "Superheroes API is running!"

from models import Hero, Power, HeroPower

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

from flask import Flask
from flask_cors import CORS

from routes.mqtt_routes import mqtt_bp
from routes.dispositivos_routes import dispositivos_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(mqtt_bp)
app.register_blueprint(dispositivos_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
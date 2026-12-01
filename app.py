from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
from database import db
from flask_jwt_extended import JWTManager
import os
from models import personaModel, usuarioModel

load_dotenv()

api = Flask(__name__)

api.config['UPLOAD_FOLDER']='./static/fotos/'

"""
cors = CORS(api, resources={
    r"/static/*": {"origins": "*"},
    r"/api/*": {"origins": "*"}
    })
    """
    
CORS(
    api,
    resources={
        r"/api/*": {
            "origins": [
                "http://localhost:5173",
                "http://localhost:3000",
            ],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
        }
    },
)

CORS(api)


DB_USER = os.getenv("DB_USER")
DB_NAME=os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_HOST=os.getenv("DB_HOST")

api.config['SQLALCHEMY_DATABASE_URI']=f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
api.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

api.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'clave-secreta-jwt-extended-key')

db.init_app(api)

jwt = JWTManager(api)

from routers.usuarioRouter import *

if __name__ =='__main__':
    with api.app_context():
        db.create_all() # Genera las tablas en el motor de base de datos si no existen
    api.run(port=5000,host="0.0.0.0",debug=True)
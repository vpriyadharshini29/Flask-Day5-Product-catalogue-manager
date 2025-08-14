import pymysql
pymysql.install_as_MySQLdb()
from flask_sqlalchemy import SQLAlchemy

USERNAME = 'root'
PASSWORD = 'mysql'
HOST = 'localhost'
DB_NAME = 'product_catalog'
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}/{DB_NAME}"
SQLALCHEMY_TRACK_MODIFICATIONS = False
db = SQLAlchemy()

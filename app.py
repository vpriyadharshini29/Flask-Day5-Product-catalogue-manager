from flask import Flask
from config import db, SQLALCHEMY_DATABASE_URI, DB_NAME, USERNAME, PASSWORD, HOST
import pymysql
import sqlalchemy
from routes import bp

def create_database_if_not_exists():
    conn = pymysql.connect(host=HOST, user=USERNAME, password=PASSWORD)
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
    conn.close()

app = Flask(__name__)
app.config.from_object('config')
create_database_if_not_exists()
db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(bp)

if __name__ == '__main__':
    app.run(debug=True)

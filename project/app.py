from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://admin:password@database-1.c8fy8ms2eixr.us-east-1.rds.amazonaws.com:3306/auth_db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)


# Sample model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

@app.route('/')
def index():
    db.create_all() 
    return jsonify({'message': 'Connected to RDS MySQL with Flask!'})


if __name__ == '__main__':
    app.run(debug=True)
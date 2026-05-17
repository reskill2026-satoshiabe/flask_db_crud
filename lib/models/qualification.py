from lib.db import db

class Qualification(db.Model):

    __tablename__ = 'qualification'

    # ID
    qualification_id = db.Column(db.Integer, primary_key=True)

    # 資格名
    name = db.Column(db.String(100))
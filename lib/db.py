from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from lib import config

db = SQLAlchemy()

import lib.models

def init_db(app):
    app.config.from_object(config) # DB設定を読み込み
    db.init_app(app)    # アプリとDBを連携
    Migrate(app, db)    # マイグレ初期化

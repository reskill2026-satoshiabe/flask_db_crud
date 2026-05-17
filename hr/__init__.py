from flask import Flask

app = Flask(__name__)

app.config.from_object('hr.config')

from hr.views import employee, department, qualification
app.register_blueprint(employee.employee, url_prefix='/employee')
app.register_blueprint(department.department, url_prefix='/department')
app.register_blueprint(qualification.qualification, url_prefix='/qualification')

app.config.from_object('lib.config')
from lib.db import init_db
init_db(app)

from hr.views import top

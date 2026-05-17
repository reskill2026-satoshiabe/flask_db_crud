from flask import render_template, request, Blueprint, url_for

from lib.models import Department

department = Blueprint('department', __name__)

@department.route('/')
def index():
    departments = Department.query.all()
    return render_template('department/index.html', departments=departments)

@department.route('/<int:dept_id>', methods=['GET'])
def show(dept_id):

    department = Department.query.get(dept_id)

    return render_template('department/show.html', department=department)
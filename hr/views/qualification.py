from flask import render_template, request, Blueprint, url_for

from lib.models import Qualification

qualification = Blueprint('qualification', __name__)

@qualification.route('/', methods=['GET'])
def index():
    qualifications = Qualification.query.all()
    return render_template('qualification/index.html', qualifications=qualifications)

@qualification.route('/show/<int:qualification_id>', methods=['GET'])
def show(qualification_id):
    qualification = Qualification.query.get(qualification_id)
    return render_template('qualification/show.html', qualification=qualification)
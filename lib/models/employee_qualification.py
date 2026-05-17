from lib.db import db

class EmployeeQualification(db.Model):

    __tablename__ = 'employee_qualification'

    # 従業員ID
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.emp_id'), primary_key=True)
    # 資格ID
    qualification_id = db.Column(db.Integer, db.ForeignKey('qualification.qualification_id'), primary_key=True)

    # 取得日
    acquisition_date = db.Column(db.Date, nullable=False)

    # 外部キー
    employee = db.relationship(
        'Employee',
        primaryjoin="EmployeeQualification.employee_id == Employee.emp_id",
        foreign_keys = [employee_id],
        backref='qualifications_held_by_this_employee', 
        uselist=False
    )

    # 外部キー
    qualification = db.relationship(
        'Qualification',
        primaryjoin="EmployeeQualification.qualification_id == Qualification.qualification_id",
        foreign_keys=[qualification_id],
        backref='employees_with_this_qualification', 
        uselist=False
    )
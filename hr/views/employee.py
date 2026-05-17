from flask import render_template, request, Blueprint, url_for, session, flash, redirect

from lib.models import Employee, Department, Qualification, EmployeeQualification
from lib.db import db

from datetime import date

employee = Blueprint('employee', __name__)

@employee.route('/', methods=['GET'])
def index():
    search_dept_id = request.args.get('search_dept_id', type=int)
    search_gender = request.args.get('search_gender', type=int)
    search_emp_name_keyword = request.args.get('search_emp_name_keyword')
    print(f'検索 search_dept_id = {search_dept_id}')
    print(f'検索 search_gender = {search_gender}')
    print(f'検索 search_emp_name_keyword = {search_emp_name_keyword}')

    if search_dept_id:
        if search_dept_id==0:
            employees = Employee.query.order_by(Employee.emp_id).all()
        else:
            employees = Employee.query.filter(Employee.dept_id==search_dept_id).order_by(Employee.emp_id)
    elif search_gender:
        if search_gender==0:
            employees = Employee.query.order_by(Employee.emp_id).all()
        else:
            employees = Employee.query.filter(Employee.gender==search_gender).order_by(Employee.emp_id)
        search_dept_id = 0
    elif search_emp_name_keyword:
        employees = Employee.query.filter(Employee.emp_name.like('%'+search_emp_name_keyword+'%'))
        search_dept_id = 0
    else:
        # 無検索
        search_dept_id = 0
        employees = Employee.query.order_by(Employee.emp_id).all()

    # 部署のドロップダウンリスト、ラジオボタンのため
    departments = Department.query.all()
    
    return render_template('employee/index.html', employees=employees, departments=departments, search_dept_id=search_dept_id)

@employee.route('/<int:emp_id>', methods=['GET'])
def show(emp_id):

    employee = Employee.query.get(emp_id)

    return render_template('employee/show.html', employee=employee)

@employee.route('/new', methods=['GET'])
def new():

    # 部署のドロップダウンリスト、ラジオボタンのため
    departments = Department.query.all()

    today = date.today()
    try:
        default_birthday = today.replace(year=today.year - 30)
    except ValueError:
        default_birthday = date(today.year - 30, 2, 28)

    return render_template('employee/new.html', departments=departments, today=today, default_birthday=default_birthday)

@employee.route('/create', methods=['POST'])
def create():
    dept_id = request.form.get('dept_id', type=int)
    emp_name = request.form.get('emp_name')
    birthday = request.form.get('birthday')
    hiredate = request.form.get('hiredate')
    gender = request.form.get('gender', type=int)
    sal = request.form.get('sal', default=0.0, type=float)
    comm = request.form.get('comm', default=0.0, type=float)

    print(dept_id, emp_name, birthday, hiredate, gender, sal, comm)

    employee = Employee(dept_id=dept_id, emp_name=emp_name, birthday=birthday, hiredate=hiredate, gender=gender, sal=sal, comm=comm)

    try:
        db.session.add(employee)
        db.session.commit()
    except Exception as e:
        print(e)
        flash('登録できませんでした', 'danger')
        return redirect(url_for('employee.new'))
    flash('従業員を登録しました', 'success')
    return redirect(url_for('employee.index'))

@employee.route('/<int:emp_id>/edit', methods=['GET'])
def edit(emp_id):
    
    print(f'[employee.edit()]: emp_id = {emp_id}')
    
    employee = Employee.query.get(emp_id)
    departments = Department.query.all()
    qualifications = Qualification.query.all()

    return render_template('employee/edit.html', employee=employee, departments=departments, qualifications=qualifications)

@employee.route('/<int:emp_id>/update', methods=['POST'])
def update(emp_id):

    emp_name = request.form.get('emp_name')
    birthday = request.form.get('birthday')
    hiredate = request.form.get('hiredate')
    gender = request.form.get('gender', type=int)
    sal = request.form.get('sal', type=float)
    comm = request.form.get('comm', type=float)

    print(f'[employee.update()]: emp_id = {emp_id}')
    print(f'[employee.update()]: emp_name = {emp_name}')
    print(f'[employee.update()]: birthday = {birthday}')
    print(f'[employee.update()]: hiredate = {hiredate}')
    print(f'[employee.update()]: gender = {gender}')
    print(f'[employee.update()]: sal = {sal}')
    print(f'[employee.update()]: comm = {comm}')

    employee = Employee.query.get(emp_id)
    employee.emp_name = emp_name
    employee.birthday = birthday
    employee.hiredate = hiredate
    employee.gender = gender
    employee.sal = sal
    employee.comm = comm

    held_qualification_ids = request.form.getlist('held_qualification_ids') # 保有資格のIDのリスト
    new_held_qualification_ids = [int(q_id) for q_id in held_qualification_ids]
    print(f'[employee.update()]: held_qualifacation_ids = {new_held_qualification_ids}')

    current_held_qualification_ids = EmployeeQualification.query.filter_by(employee_id=emp_id).all()
    current_held_qualification_ids = [rel.qualification_id for rel in current_held_qualification_ids]

    # --- 差分を計算する ---
    # A. 編集画面で新しくチェックが付いた資格のID
    ids_to_add = set(new_held_qualification_ids) - set(current_held_qualification_ids)

    # B. 編集画面で今回チェックが外された資格ID（実務上あまりないと思うが…）
    ids_to_remove = set(current_held_qualification_ids) - set(new_held_qualification_ids)    

    try:
        # A. 編集画面で新しくチェックが付いた資格のID
        for q_id in ids_to_add:
            new_relation = EmployeeQualification(
            employee_id=emp_id,
            qualification_id=q_id,
            acquisition_date=date.today() # 新規追加なので今日でOK
            )
            db.session.add(new_relation)

        # B. 編集画面で今回チェックが外された資格ID（実務上あまりないと思うが…）
        if ids_to_remove:
            EmployeeQualification.query.filter(
                EmployeeQualification.employee_id == emp_id,
                EmployeeQualification.qualification_id.in_(ids_to_remove)
            ).delete(synchronize_session=False)

        db.session.commit()

    except Exception as e:
        print(e)
        flash('更新できませんでした', 'danger')
        return redirect(url_for('employee.show', emp_id=emp_id))
    flash('従業員を更新しました', 'success')
    return redirect(url_for('employee.show', emp_id=emp_id))
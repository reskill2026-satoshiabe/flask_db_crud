from lib.db import db

class Employee(db.Model):

    __tablename__ = 'employee'

    # 従業員ID
    emp_id = db.Column(db.Integer, primary_key=True)

    # 部署ID
    dept_id = db.Column(db.Integer, db.ForeignKey('department.dept_id'))

    # 従業員名
    emp_name = db.Column(db.String(20))

    # 誕生日
    birthday = db.Column(db.Date)

    # 入社日
    hiredate = db.Column(db.Date)

    # 性別
    gender = db.Column(db.Integer)
    
    # property: 性別を文字列化
    @property
    def gender_label(self):
        labels = {1: '男性', 2: '女性'}
        return labels.get(self.gender, 'その他')

    # 給与
    sal = db.Column(db.Numeric(9,2))

    # コミッション
    comm = db.Column(db.Numeric(7,2))

    # 外部キー dept_id に紐づくリレーションシップdepartmentテーブル
    department = db.relationship(
        'Department',                                           # 紐づける対象のモデル（クラス）名
        primaryjoin="Employee.dept_id == Department.dept_id",   # SQLの ON 句にあたる結合条件（今回は省略可）
        foreign_keys=[dept_id],                                 # こちら側の外部キー名（employeeに他に外部キーdept_idが無いため省略可）
        backref='belong_employees',                             # 相手（Department）側から逆参照する時のプロパティ名（逆参照不要なら省略可）
        uselist=False                                           # 1対1の関係にする（結果をリストではなく単一オブジェクトにする）
        )

    # property: departmentテーブルの列mgr_idのさらに先に繋がるemployeeのemp_name
    @property
    def mgr_name(self):
        return self.department.mgr_employee.emp_name
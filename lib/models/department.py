from lib.db import db

class Department(db.Model):
    
    __tablename__ = 'department'

    # 部署ID
    dept_id = db.Column(db.Integer, primary_key=True)
    
    # 部署名
    dept_name = db.Column(db.String(20))

    # ロケーション
    loc = db.Column(db.String(32))

    # 上司ID
    mgr_id = db.Column(db.Integer, db.ForeignKey('employee.emp_id', use_alter=True, name="fk_dept_mgr"))

    # 親部署ID
    parent_dept_id = db.Column(db.Integer, db.ForeignKey('department.dept_id'))

    # 外部キー mgr_id に紐づくリレーションシップemployeeテーブル
    # パラメーターforeign_keysは、こちら側のテーブルの列名
    mgr_employee = db.relationship(
        'Employee',                                         # 紐づける対象のモデル（クラス）名
        primaryjoin="Department.mgr_id == Employee.emp_id", # SQLの ON 句にあたる結合条件（今回は省略可）
        foreign_keys=[mgr_id],                              # こちら側の外部キー名（省略可）
        uselist=False                                       # 1対1の関係にする（結果をリストではなく単一オブジェクトにする）
        )

    # db.relationship('xxx') のxxxがこのクラス名と同じだから自己参照
    # 自己参照の時は、remote_sideは相手先の紐づく列名の指定が必要
    # foreign_keysはこちらの列名
    parent_department = db.relationship(
        'Department',                                       # 紐づける対象のモデル（クラス）名
        primaryjoin="Department.parent_dept_id == Department.dept_id", # SQLの ON 句にあたる結合条件（今回は省略可）
        remote_side=[dept_id], 
        foreign_keys=[parent_dept_id], 
        backref='children_departments', 
        uselist=False
        )

    
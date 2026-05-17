COMMENT ON TABLE employee IS '従業員一覧テーブル';
COMMENT ON COLUMN employee.emp_id IS '従業員ID';
COMMENT ON COLUMN employee.dept_id IS '部署ID';
COMMENT ON COLUMN employee.emp_name IS '従業員名';
COMMENT ON COLUMN employee.birthday IS '生年月日';
COMMENT ON COLUMN employee.hiredate IS '入社年月日';
COMMENT ON COLUMN employee.gender IS '性別';
COMMENT ON COLUMN employee.sal IS '給与';
COMMENT ON COLUMN employee.comm IS 'コミッション';

COMMENT ON TABLE department IS '部署一覧テーブル';
COMMENT ON COLUMN department.dept_id IS '部署ID';
COMMENT ON COLUMN department.dept_name IS '部署名';
COMMENT ON COLUMN department.loc IS 'ロケーション';
COMMENT ON COLUMN department.mgr_id IS '上長ID';
COMMENT ON COLUMN department.parent_dept_id IS '親部署ID';

COMMENT ON TABLE qualification IS '資格一覧テーブル';
COMMENT ON TABLE employee_qualification IS '従業員-資格（多対多）対応テーブル';

TRUNCATE TABLE employee RESTART IDENTITY CASCADE;
TRUNCATE TABLE department RESTART IDENTITY CASCADE;
TRUNCATE TABLE qualification RESTART IDENTITY CASCADE;
TRUNCATE TABLE employee_qualification CASCADE;

BEGIN;
-- 制約のチェックを一時的に無効化
SET CONSTRAINTS ALL DEFERRED; 
-- またはテーブル単位で
ALTER TABLE department DISABLE TRIGGER ALL;
ALTER TABLE employee DISABLE TRIGGER ALL;
ALTER TABLE qualification DISABLE TRIGGER ALL;

INSERT INTO department(dept_name,loc,mgr_id,parent_dept_id)
VALUES('営業部','東京都千代田区',1,3);
INSERT INTO department(dept_name,loc,mgr_id,parent_dept_id)
VALUES('開発部','東京都港区',3,3);
INSERT INTO department(dept_name,loc,mgr_id,parent_dept_id)
VALUES('企画部','東京都中央区',5,4);
INSERT INTO department(dept_name,loc,mgr_id,parent_dept_id)
VALUES('管理部','東京都台東区',8,4);
INSERT INTO department(dept_name,loc,mgr_id,parent_dept_id)
VALUES('製造部','東京都大田区',NULL,5);


INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(1,'羽生 章洋','1978/10/10','1990/12/17',1,800,100);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(1,'釜本 喜美子','1975/05/20','1991/02/20',2,1600,10);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(2,'安部 弘江','1974/06/01','1991/02/22',2,1250,NULL);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(2,'松村 秀和','1970/09/13','1991/04/02',1,2975,NULL);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(3,'萩原 恵理子','1985/03/16','2008/09/28',2,1250,10);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(3,'岡田 奈緒子','1983/12/24','2007/05/01',2,2850,10);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(3,'井上 尚志','1971/10/17','2000/11/15',1,2450,10);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(4,'西口 麻衣子','1986/12/14','2008/12/03',2,3000,NULL);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(4,'滝本 順三','1978/04/02','2004/12/18',1,5000,NULL);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(4,'工藤 新一','1990/02/10','1999/04/01',1,1500,NULL);
INSERT INTO employee(dept_id,emp_name,birthday,hiredate,gender,sal,comm)
VALUES(9,'毛利 光太郎','1970/12/31','1990/04/01',1,8000,NULL);


INSERT INTO qualification(name)
VALUES('普通自動車運転免許');
INSERT INTO qualification(name)
VALUES('ITパスポート');
INSERT INTO qualification(name)
VALUES('基本情報技術者');
INSERT INTO qualification(name)
VALUES('応用情報技術者');
INSERT INTO qualification(name)
VALUES('ITストラテジスト');

-- 無効化したトリガーを戻す
ALTER TABLE department ENABLE TRIGGER ALL;
ALTER TABLE employee ENABLE TRIGGER ALL;
ALTER TABLE qualification ENABLE TRIGGER ALL;


INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(1, 1, '1998/10/10');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(2, 1, '1995/05/20');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(3, 1, '1994/08/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(3, 2, '2000/04/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(3, 3, '2005/04/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(3, 4, '2008/07/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(4, 1, '1990/11/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(4, 2, '2003/07/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(4, 3, '2006/04/01');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(5, 1, '2005/12/03');
INSERT INTO employee_qualification(employee_id, qualification_id, acquisition_date)
VALUES(5, 2, '2010/07/01');



COMMIT;

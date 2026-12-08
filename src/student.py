"""学生成绩管理：增删改查。"""

students = []


def add_student(name, score):
    """添加学生，返回新增记录。"""
    student = {"name": name, "score": float(score)}
    students.append(student)
    return student


def list_students():
    """返回全部学生。"""
    return students


def update_student(name, new_score):
    """按姓名修改成绩，成功返回 True。"""
    for student in students:
        if student["name"] == name:
            student["score"] = float(new_score)
            return True
    return False


def delete_student(name):
    """按姓名删除，成功返回 True。"""
    for index, student in enumerate(students):
        if student["name"] == name:
            del students[index]
            return True
    return False
print('init')
from student import list_students


def show_students():
    """打印全部学生。"""
    for student in list_students():
        print(student)


def menu():
    print("1.添加学生 2.查看学生 3.退出")


if __name__ == "__main__":
    menu()
    print("当前学生人数:", len(list_students()))

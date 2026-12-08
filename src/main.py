print('init')
from student import list_students


def menu():
    print("1.添加学生 2.退出 3.查看学生")


if __name__ == "__main__":
    menu()
    print("当前学生人数:", len(list_students()))

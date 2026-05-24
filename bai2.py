branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

total_students = 0

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")


""" 
Do biến total_students được khai báo ở ngoài vòng lặp nên mỗi lần nhập chi nhánh 1 xong đến
chi nhánh tiếp theo thì biến không được reset về 0 mà vẫn tích lũy lên 
đến khi nhập chi nhánh 2 là 60 sẽ cộng dồn vào và hiển thị lên  143
chi nhánh 3 cũng vậy

"""
# sửa code 
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))



for branch in range(1, branch_count + 1):
    total_students = 0
    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")

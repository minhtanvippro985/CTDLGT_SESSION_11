from datetime import date


class Jobs:
    def __init__(self , code , job_name , date , status):
        self.code = code 
        self.job_name = job_name
        self.date = date
        self.status = status
    def job_display(self):
        return f"{self.code} - {self.job_name} - {self.date} - {self.status}"


class Stacks:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def push(self , item):
        self.items.append(item)
    def pop_delete(self):
        if self.is_empty():
            return None
        return self.items.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]



def menu_display():
    print("""
--------------- QUẢN LÝ CÔNG VIỆC -----------------
1.	Thêm mới 1 công việc
2.	Hiển thị tất cả công việc
3.	Tìm kiếm công việc theo mã công việc
4.	Tìm kiếm công việc theo tên công việc
5.	Cập nhật thông tin công việc
6.	Thoát.
""")

def add_job(stack):
    input_code = input("Nhập mã công việc: ").strip()
    input_name = input("Nhập tên công việc: ").strip()
    input_date = date.today()

    job = Jobs(input_code, input_name, input_date, "ACTIVE")
    stack.push(job)
    print("Đã thêm công việc mới vào Stack!")

def display_stacks(stack):
    if stack.is_empty():
        print("Danh sách công việc đang rỗng.")
        return
    for item in reversed(stack.items):
        print(item.job_display())


def search_by_code(stack):
    if stack.is_empty():
        print("Danh sách đang rỗng")
        return
    input_target = input("Nhập mã công việc muốn tìm").strip()
    found = False
    for item in reversed(stack.items):
        if item.code == input_target:
            print(f"{item.code} - {item.job_name} - {item.date}")
            found = True
            break
    if found == False:
        print(f"Không tìm thấy {input_target}")
        
        
def search_by_name(stack):
    if stack.is_empty():
        print("Danh sách đang rỗng")
        return
    input_targetname = input("Nhập tên muốn tìm").strip()
    result = []
    for item in reversed(stack.items):
        if item.job_name.strip().startswith(input_targetname):
            result.append(item)
    if len(result) == 0:
        print(f"Không tìm thấy kết quả phù hợp cho {input_targetname}")

def update_job(stack):
    if stack.is_empty():
        print("Danh sách đang rỗng")
        return
    input_target = input("Nhập mã công việc muốn tìm").strip()
    found = False
    for item in reversed(stack.items):
        if item.code == input_target:
            found = True
            print(f"Đang cập nhật {item.code}")
            new_name = input("Nhập tên công việc mới : ").strip()
            new_date = input("Nhập ngày thực hiện mới : ").strip()
            new_status = input("Nhập trạng thái mới: ").strip()

            if new_name:
                item.job_name = new_name
            if new_date:
                item.date = new_date
            if new_status:
                item.status = new_status
            break
    if found == False:
            print(f"Không tìm thấy {input_target}")

def main():
    stack = Stacks()
    while True:
        menu_display()
        input_choice = input("Nhập lựa chọn của bạn")
        
        match input_choice:
            case "1":
                add_job(stack)
            case "2":
                display_stacks(stack)
            case "3":
                search_by_code(stack)
            case "4":
                search_by_name(stack)
            case "5":
                update_job(stack)
            case "6":
                print("Đang thoát chương trình")
                break
            case _:
                print("Nhập lựa chọn từ 1 - 6")

main()
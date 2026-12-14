"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()

    while True:
        show_menu()
        try:
            input_choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if input_choice == "1":
            for idx, template in enumerate(templates, start=1):
                print(f"{idx}. {template}")
        elif input_choice == "2":
            try:
                raw_template = input("Mẫu in: ")
                add_template(templates, raw_template)
                print(f"Đã thêm mẫu {len(templates)}.")
            except EOFError:
                break
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif input_choice == "3":
            print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
            try:
                check_mode = input("Chọn cách kiểm tra: ").strip()
            except EOFError:
                break

            if check_mode not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            try:
                raw_template = input("Mẫu in: ")
                clean(raw_template)
                error_msg = check_template(raw_template)
            except EOFError:
                break
            except ValueError as err:
                print(f"Lỗi: {err}")
                continue

            if check_mode == "1":
                print("Hợp lệ" if is_balanced(raw_template) else "Không hợp lệ")
            else:
                print("Hợp lệ" if error_msg is None else error_msg)
        elif input_choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
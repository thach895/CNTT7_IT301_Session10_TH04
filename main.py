"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            text = input("Mã bài: ")
            try:
                print(f"Đang đọc: {visit(reader, text)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                print(f"Đang đọc: {go_back(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                print(f"Đang đọc: {go_forward(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            while True:
                print()
                print("===== XEM LỊCH SỬ =====")
                print("1. Danh sách quay lại")
                print("2. Danh sách tiến tới")
                print("3. Về menu chính")
                history_choice = input("Chọn danh sách (1-3): ").strip()

                if history_choice == "1":
                    articles = history(reader, "back")
                    print(", ".join(articles) if articles else "(trống)")
                elif history_choice == "2":
                    articles = history(reader, "forward")
                    print(", ".join(articles) if articles else "(trống)")
                elif history_choice == "3":
                    break
                else:
                    print("Lựa chọn không hợp lệ.")
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()

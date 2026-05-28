'''
1. Phân tích và thiết kế giải pháp
    1.1. input/output
        input: Lựa chon menu (int), mã đơn hàng mới (str), mã đơn hàng cần xóa (str)
        output: hiển thị menu, hiển thị danh sách, danh sách sau khi thêm mới đơn hàng, danh sách sau khi xóa đơn hàng, báo lỗi, thông báo kết thúc đơn hàng
    1.2. Đề xuất giải pháp
        chức năng 1:
            kiểm tra danh sách rỗng: dùng len ()
            in danh sách for + enumerate()
        chức năng 2:
            nhập mã đơn mới
            chuẩn hóa dữ liệu: .strip(), .upper()
            Thêm append()
        chức năng 3:
            nhạp mã đơn cần xóa
            in để kiểm tra tồn tại
            nêu tồn tại dùng remove() - xóa
            nếu không - báo không tìm thấy
        chức năng 4:
            Thoát - break()
    1.3. Pseudocode
        khởi tạo order_list

        lặp vô hạn
            hiển thị menu
            match choice:
                case 1:
                    nếu rỗng:
                        báo danh sách chống
                    ngược lại:
                        in ra danh sách
                case 2:
                    Nhập mã đơn mới:
                    chuẩn hóa dữ liệu
                    thêm vào danh sách
                case 3:
                    nhập mã cần xóa
                    kiểm tra tồn tại
                    nếu tồn tại:
                        xóa đơn
                    ngược lại:
                        báo không tìm thấy
                case 4:
                    thoát
'''

order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = int(input("""
        ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Thêm đơn hàng mới
        3. Xóa đơn hàng theo mã
        4. Thoát chương trình
"""))
    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống")
            else:
                print("Danh sách đơn hàng hiện tại: ")

                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(new_order)
            print(f"Danh sách đơn hàng mới : {order_list}")
        case 3:
            delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()

            if delete_order in order_list:
                order_list.remove(delete_order)
                print(f"Danh sách đơn hàng sau khi xóa: {order_list}")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa")
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ!!!")
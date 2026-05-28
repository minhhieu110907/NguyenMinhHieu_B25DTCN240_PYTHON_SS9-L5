order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
Nhập vào lựa chọn của bạn:
"""))
    if choice == 1:
        if len(order_list) != 0:
            print("Danh sách đơn hàng hiện tại:")
            for i,order in enumerate(order_list, start = 1):
                print(f"{i}: {order}")
        else:
            print("Danh sách đơn hàng hiện đang trống.")

    elif choice == 2:
        order_code = input("Nhập mã đơn hàng cần gán tài xế: ").strip().upper()

        if order_code == "":
            print("Mã đơn không được để trống!")
            continue
        
        found = False
        for i in range(len(order_list)):
            code, status = order_list[i].split(" - ")
            if code == order_code:
                found = True
                if status == "PENDING":
                    order_list[i] = f"{code} - ASSIGNED"
                    print("Gán tài xế thành công.")

                else:
                    print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                    break

        if not found:
            print("Không tìm thấy mã đơn hàng.")

    elif choice == 3:
        order_code = input("Nhập mã đơn hàng cần cập nhật: ")
        order_code = order_code.strip().upper()

        found = False

        for i in range(len(order_list)):
            code, status = order_list[i].split(" - ")
            if code == order_code:
                found = True
                if status == "ASSIGNED":
                    order_list[i] = f"{code} - DELIVERING"
                    print("Đơn hàng đã chuyển sang trạng thái DELIVERING.")

                elif status == "DELIVERING":
                    order_list[i] = f"{code} - COMPLETED"
                    print("Đơn hàng đã hoàn tất.")

                elif status == "PENDING":
                    print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")

                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")

                elif status == "CANCELLED":
                    print("Đơn hàng đã bị hủy, không thể cập nhật.")

                break
            if not found:
                print("Không tìm thấy mã đơn hàng.")

    elif choice == 4:
        order_code = input("Nhập mã đơn hàng cần hủy: ")
        order_code = order_code.strip().upper()

        found = False

        for i in range(len(order_list)):
            code, status = order_list[i].split(" - ")
            if code == order_code:
                found = True

            if status == "PENDING" or status == "ASSIGNED":
                order_list[i] = f"{code} - CANCELLED"
                print("Hủy đơn hàng thành công.")

            elif status == "DELIVERING":
                print("Đơn hàng đang được giao, không thể hủy.")

            elif status == "COMPLETED":
                print("Đơn hàng đã hoàn tất, không thể hủy.")

            elif status == "CANCELLED":
                print("Đơn hàng đã được hủy trước đó.")
            break

        if not found:
            print("Không tìm thấy mã đơn hàng.")
    elif choice == 5:
        print("Thoát chương trình.")
        break

    elif choice not in [1,2,3,4,5]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
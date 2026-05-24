laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:
    print("--- HỆ THỐNG QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn (0-4): ")

    if choice == "0":
        print("Đã thoát chương trình!")
        break
    elif choice == "1":
        print(f"Laptop ({laptop_stock}): ", end="") 
        for i in range(laptop_stock):
            print("*", end=" ")
        print()

        print(f"Điện thoại ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end=" ")
        print()

        print(f"Máy tính bảng ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end=" ")
        print()
    elif choice == "2":
        item_choice = input("Chọn mặt hàng muốn nhập (1-Laptop, 2-Điện thoại, 3-Máy tính bảng): ")

        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                qty = int(input("Nhập số lượng cần thêm: "))
                if qty >= 0:
                    break
                print("Số lượng không hợp lệ! Vui lòng nhập lại.")

            if item_choice == "1":
                laptop_stock += qty
                print(f"Đã nhập thêm {qty} laptop thành công.")
            elif item_choice == "2":
                phone_stock += qty
                print(f"Đã nhập thêm {qty} điện thoại thành công.")
            elif item_choice == "3":
                tablet_stock += qty
                print(f"Đã nhập thêm {qty} máy tính bảng thành công.")
        else:
            print("Mặt hàng chọn không hợp lệ! Hủy giao dịch.")
    elif choice == "3":
        item_choice = input("Chọn mặt hàng muốn xuất (1-Laptop, 2-Điện thoại, 3-Máy tính bảng): ")

        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                qty = int(input("Nhập số lượng cần xuất: "))
                if qty >= 0:
                    break
                print("Số lượng không hợp lệ! Vui lòng nhập lại.")

            if item_choice == "1":
                if qty > laptop_stock:
                    print("Không đủ hàng! Giao dịch bị hủy.")
                else:
                    laptop_stock -= qty
                    print(f"Đã xuất {qty} laptop thành công.")
            elif item_choice == "2":
                if qty > phone_stock:
                    print("Không đủ hàng! Giao dịch bị hủy.")
                else:
                    phone_stock -= qty
                    print(f"Đã xuất {qty} điện thoại thành công.")
            elif item_choice == "3":
                if qty > tablet_stock:
                    print("Không đủ hàng! Giao dịch bị hủy.")
                else:
                    tablet_stock -= qty
                    print(f"Đã xuất {qty} máy tính bảng thành công.")
        else:
            print("Mặt hàng chọn không hợp lệ! Hủy giao dịch.")
    elif choice == "4":
        warning = False
        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")
            warning = True

        if phone_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng điện thoại sắp hết (Chỉ còn {phone_stock} sản phẩm)")
            warning = True

        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Mặt hàng máy tính bảng sắp hết (Chỉ còn {tablet_stock} sản phẩm)")
            warning = True
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")
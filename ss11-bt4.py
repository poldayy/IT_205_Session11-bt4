# Sử dụng List chứa Dictionary để lưu thông tin sản phẩm
# Sử dụng while để xây dựng menu quản lý
# Sử dụng for để duyệt và tìm kiếm sản phẩm theo mã
# Sử dụng strip() và upper() để chuẩn hóa mã sản phẩm
# Sử dụng if/elif/else để xử lý nghiệp vụ bán hàng và nhập kho
# Sử dụng isdigit() để kiểm tra dữ liệu số hợp lệ
# Sử dụng phép gán để cập nhật tồn kho và số lượng đã bán
# Sử dụng biến total_revenue để tính tổng doanh thu cửa hàng
# Sử dụng biến max_sold để tìm sản phẩm bán chạy nhất
# Sử dụng break để thoát chương trình=====
# HỆ THỐNG VẬN HÀNH YOD=====

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    # CHỨC NĂNG 1
    if choice == "1":

        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    # CHỨC NĂNG 2
    elif choice == "2":

        product_id = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                buy_quantity = input(
                    "Nhập số lượng khách mua: "
                )

                if not buy_quantity.isdigit():
                    print("Số lượng mua không hợp lệ")
                    break

                buy_quantity = int(buy_quantity)

                if buy_quantity <= 0:
                    print("Số lượng mua không hợp lệ")

                elif buy_quantity > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")

                else:
                    product["quantity"] -= buy_quantity
                    product["sold"] += buy_quantity

                    total_price = buy_quantity * product["price"]

                    print("Bán hàng thành công!")
                    print("Khách cần thanh toán:",
                          total_price, "VNĐ")

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần bán")

    # CHỨC NĂNG 3
    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        found = False

        for product in product_list:

            if product["product_id"] == product_id:

                found = True

                import_quantity = input(
                    "Nhập số lượng nhập thêm: "
                )

                if not import_quantity.isdigit():
                    print("Số lượng nhập kho không hợp lệ")
                    break

                import_quantity = int(import_quantity)

                if import_quantity <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                else:
                    product["quantity"] += import_quantity

                    print("Nhập kho thành công!")
                    print(
                        "Tồn kho hiện tại:",
                        product["quantity"]
                    )

                break

        if found == False:
            print("Không tìm thấy sản phẩm cần nhập kho")

    # CHỨC NĂNG 4
    elif choice == "4":

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        total_revenue = 0

        max_sold = -1
        best_seller = ""

        for i in range(len(product_list)):

            revenue = (
                product_list[i]["price"]
                * product_list[i]["sold"]
            )

            total_revenue += revenue

            print(
                f"{i+1}. "
                f"{product_list[i]['product_name']} | "
                f"Đã bán: {product_list[i]['sold']} | "
                f"Doanh thu: {revenue}"
            )

            if product_list[i]["sold"] > max_sold:
                max_sold = product_list[i]["sold"]
                best_seller = product_list[i]["product_name"]

        print("\nTổng doanh thu:", total_revenue)

        if max_sold == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("Sản phẩm bán chạy nhất:",
                  best_seller)

    # CHỨC NĂNG 5
    elif choice == "5":
        print("Thoát chương trình.")
        break

    # MENU KHÔNG HỢP LỆ
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
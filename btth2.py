# Phân tích bài toán
# Hệ thống được xây dựng nhằm hỗ trợ nhân viên vận hành xử lý và chuẩn hóa thông tin sản phẩm trước khi hiển thị trên sàn thương mại điện tử. Chương trình cho phép nhập các thông tin như tên shop, tên sản phẩm, mô tả sản phẩm, danh mục sản phẩm và danh sách từ khóa tìm kiếm.
# Sau khi nhập dữ liệu, hệ thống thực hiện các thao tác xử lý chuỗi như loại bỏ khoảng trắng thừa, chuẩn hóa chữ hoa/chữ thường, đếm độ dài mô tả, đếm số lượng từ khóa và hiển thị báo cáo thống kê. Ngoài ra chương trình còn hỗ trợ chuẩn hóa tên shop, kiểm tra mã giảm giá hợp lệ và tìm kiếm, thay thế từ khóa trong mô tả sản phẩm.
# Chương trình được xây dựng theo mô hình menu CLI, cho phép người dùng lựa chọn các chức năng và xử lý các trường hợp nhập sai dữ liệu nhằm đảm bảo tính chính xác của thông tin sản phẩm.
# Input
# Tên shop
# Tên sản phẩm
# Mô tả sản phẩm
# Danh mục sản phẩm
# Danh sách từ khóa
# Mã giảm giá
# Từ khóa cần tìm
# Từ khóa thay thế
# Lựa chọn menu
# Output
# Thông tin sản phẩm sau khi chuẩn hóa
# Độ dài mô tả sản phẩm
# Số lượng từ khóa
# Tên shop sau khi chuẩn hóa
# Kết quả kiểm tra mã giảm giá
# Kết quả tìm kiếm và thay thế từ khóa
# Các thông báo lỗi dữ liệu
# Thông báo thoát chương trình


while True:
    print("===Hệ thống kiểm duyệt nội dung sản phẩm Shopee===")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm: ")
            keyword_list = input("Nhập danh sách từ khóa: ")

            if len(shop_name.strip()) == 0:
                print("Tên shop không được bỏ trống")
                continue

            if len(description.strip()) == 0:
                print("Mô tả sản phẩm không được rỗng")
                continue

            print(f"Tên shop: {shop_name.strip()}")
            print(f"Tên sản phẩm: {product_name.strip().title()}")
            print(f"Mô tả sản phẩm: {description.strip()}")
            print(f"Độ dài mô tả: {len(description.strip())}")
            print(f"Danh mục: {category.strip().lower()}")

            keyword_count = keyword_list.split(",")
            new_keyword = "".join(keyword_count)

            print(f"Danh sách từ khóa: {new_keyword.strip()}")
            print(f"Số lượng từ khóa: {len(keyword_count)}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")
        case "2":
            if len(shop_name.strip()) == 0:
                print("Tên shop không được bỏ trống")
            else:
                print(f"Tên shop ban đầu: {shop_name}")
                new_shop = shop_name.strip().lower()
                new_shop = "-".join(new_shop.split())
                if not new_shop.startswith("shop-"):
                    new_shop = "shop-" + new_shop
                print(f"Tên shop sau chuẩn hóa: {new_shop}")
        case "3":
            discount_code = input("Nhập mã giảm giá: ")
            if len(discount_code) == 0:
                print("Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Độ dài phải từ 6 đến 12 ký tự")
            elif not discount_code.isupper():
                print("Mã giảm giá phải viết hoa")
            elif not discount_code.isalnum():
                print("Chỉ được chứa chữ và số")
            elif not discount_code.startswith("SALE"):
                print("Phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
        case "4":
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")

            count_word = description.count(find_word)
            if count_word > 0:
                description = description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế: {description}")
            else:
                print("Không tìm thấy từ khóa")
            print(f"Số lần xuất hiện của từ khóa: {count_word}")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
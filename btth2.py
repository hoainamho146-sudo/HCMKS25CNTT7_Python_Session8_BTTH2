product_description = ""
discount_codes = ""

while True:

    print("\n+================================================+")
    print("|      HỆ THỐNG QUẢN LÝ SẢN PHẨM SHOPEE          |")
    print("+================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem thống kê       |")
    print("| 2. Chuẩn hóa tên shop                          |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                 |")
    print("| 4. Tìm kiếm và thay thế từ khóa                |")
    print("| 5. Thoát chương trình                          |")
    print("+================================================+")

    choice = input("Nhập lựa chọn (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match int(choice):

        case 1:

            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ")

            product_description = input("Nhập mô tả sản phẩm: ")

            if product_description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ")

            keywords = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            )

            shop_name = shop_name.strip()
            product_name = product_name.strip().title()
            product_description = product_description.strip()
            category = category.strip().lower()

            keywords = keywords.strip()

            if keywords == "":
                keyword_count = 0
            else:
                keyword_count = len(keywords.split(","))

            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả sản phẩm:", product_description)
            print("Độ dài mô tả:", len(product_description))
            print("Danh mục:", category)
            print("Danh sách từ khóa:", keywords)
            print("Số lượng từ khóa:", keyword_count)
            print("Mô tả chữ thường:", product_description.lower())
            print("Mô tả chữ hoa:", product_description.upper())

        case 2:

            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            print("Tên shop ban đầu:", shop_name)

            normalized_shop = shop_name.strip().lower()
            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop

            print("Tên shop chuẩn hóa:", normalized_shop)

        case 3:

            discount_code = input("Nhập mã giảm giá: ").strip()

            if discount_code == "":
                print("Mã giảm giá không được rỗng")

            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

            elif discount_code != discount_code.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ")

            elif not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

                if discount_codes == "":
                    discount_codes = discount_code
                else:
                    discount_codes = discount_codes + ", " + discount_code

                print("Danh sách mã giảm giá hiện tại:")
                print(discount_codes)

        case 4:

            if product_description == "":
                print("Chưa có mô tả sản phẩm")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")

            count = product_description.count(find_keyword)

            if count > 0:
                new_description = product_description.replace(
                    find_keyword,
                    replace_keyword
                )

                print("Số lần xuất hiện của từ khóa:", count)
                print("Mô tả sau khi thay thế:")
                print(new_description)

            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")

# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Đề xuất giải pháp: Cách sử các phương thức, hàm, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.


# input nhâp vào - Tên shop
# - Tên sản phẩm
# - Mô tả sản phẩm
# - Danh mục sản phẩm
# - Danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy
# - choice lựa chọn trong menu 
# - Từ khóa cần tìm 
# output - Tên shop sau khi loại bỏ khoảng trắng đầu và cuối
# - Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ
# - Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối
# - Độ dài mô tả sản phẩm
# - Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường
# - Danh sách từ khóa sau khi chuẩn hóa khoảng trắng
# - Số lượng từ khóa tìm kiếm
# - Mô tả sản phẩm được chuyển toàn bộ sang chữ thường
# - Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa
# - Tên shop sau khi được chuẩn hóa 

#  cách giải quyết : sử dụng vòng lặp cùng kiến thức về string method để xử lý 


#Luồng thực thi :
# Sử dụng vòng lặp while cho ng dùng lựa chọn menu , dùng choice để thiết lập biến lưu trữ đầu vào kựa chọn , dùng match case để thực hiện các chức năng cho  từng lựa chọn 
# sử dụng các method string để chuẩn hóa dữ liệu , và f string để in ra theo đúng format 
# để thêm hashtag vào list cần dùng đến append để thêm vào trong dánh sách hashtag 
# sử dùng in hoặc find để thực hiện chức năng tìm kiếm và replace để thay thế từ nghĩa thành từ khác 
# thoát chương trình thông báo và break

# code 

shop_name = ""
product_name = ""
description = "" 
category = ""
hashtag = ""

while True:
    print("""
------------------------------------------------------- 
|     HỆ THÔNG QUẦN LÝ NỘI DUNG SẢN PHẨM SHOPPEE      |
-------------------------------------------------------
1. Nhập dữ liệu sản phầm và xem báo cáo thông kê      |
2. Chuẩn hoa tên shop                                 |
3. Kiêm tra mã giảm giá hợp lệ                        |
4. Tìm kiếm và thay thế từ khóa trong mô tả sản phâm  |
5. Thoát chương trình                                 |
-------------------------------------------------------
""")
    choice = input("> Mời bạn chọn chức năng (1-5):")
    if not choice.isdigit():
        print("Lỗi lựa chọn không hợp lệ . Vui lòng chọn lại")
        continue
    else:
        choice = int(choice)
    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Mô tả về sản phẩm: ")
            category = input("Danh mục sản phẩm: ")
            hashtag = input("Mã giảm giá: ")
            shop_name = shop_name.strip().title()
            product_name = product_name.strip().title()
            description = description.strip().lower()
            category = category.strip().upper()
            hashtag = hashtag.strip().upper()
            print("----- BÁO CÁO SẢN PHẨM -----")
            print(f"Tên shop:{shop_name}")
            print(f"Tên sản phẩm:{product_name}")
            print(f"Mô tả sản phẩm:{description}")
            print(f"Danh sách mã giảm giá:{hashtag.strip()}")
            print(f"Số lượng từ khóa tìm kiếm:{len(hashtag).split(",")}")
        case 2:
            old_shop_name = input("Nhập vào tên shop ban đầu: ")
            print(f"Tên ban đầu: {old_shop_name}")
            new_shop_name = old_shop_name.strip().lower().replace(" ","-")
            print(f"Tên sau khi chuẩn hóa: {new_shop_name}")
        case 3:
            while True:
                id_sale = input("Nhập mã giảm giá: ")
                if not id_sale.strip():
                    print("Lỗi mã giảm giá bị trống vui lòng nhập lại")
                elif not id_sale.startswith("SALE"):
                    print("Lỗi mã phải bắt đầu bằng SALE")
                elif len(id_sale) < 6 or len(id_sale)>12:
                    print("Mã phải từ 6-12 ký tự")
                elif not id_sale.isupper():
                    print("Lỗi mã phải viết hoa toàn bộ")
                elif not id_sale.isalnum():
                    print("Lỗi chuỗi còn chứa các ký tự khác")
                else:
                    print("Hợp lệ")
                    hashtag = hashtag + "," +new_shop_name
                    print(hashtag)
        case 4:
            if not description.strip():
                print("Lỗi chưa có mô tả video")
            else:
                key_search = input("Nhập từ khoá cần tìm: ")
                if key_search in description:
                    new_key = input("Nhập từ khóa cần thay thế: ")
                    description = description.replace(key_search,new_key)
                    print(description.strip().lower())
                    print(f"Số lượng từ khóa tìm kiếm {description.count(key_search)}")
                else:
                    print("Không tìm thấy từ khóa cần tìm")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng nhập lại")
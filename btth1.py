# ==============================
# HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK
# ==============================

# Biến lưu dữ liệu video
username = ""
title = ""
description = ""
hashtags = []


# ------------------------------
# Hiển thị menu
# ------------------------------
def show_menu():
    print("\n===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")


# ------------------------------
# Chức năng 1
# ------------------------------
def input_and_report():
    global username, title, description, hashtags

    username = input("Nhập tên tài khoản: ").strip()

    if username == "":
        print("Tên tài khoản không được rỗng")
        return

    title = input("Nhập tiêu đề video: ").strip()

    description = input("Nhập mô tả video: ").strip()

    if description == "":
        print("Mô tả video không được rỗng")
        return

    hashtag_input = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

    hashtags = [tag.strip() for tag in hashtag_input.split(",") if tag.strip() != ""]

    print("\n===== BÁO CÁO THỐNG KÊ =====")
    print("Tên tài khoản:", username)
    print("Tiêu đề chuẩn hóa:", title.title())
    print("Mô tả:", description)
    print("Độ dài mô tả:", len(description))
    print("Số lượng từ:", len(description.split()))
    print("Danh sách hashtag:", hashtags)
    print("Số lượng hashtag:", len(hashtags))
    print("Mô tả chữ thường:", description.lower())
    print("Mô tả chữ hoa:", description.upper())


# ------------------------------
# Chức năng 2
# ------------------------------
def normalize_username():
    user = input("Nhập tên tài khoản: ").strip()

    if user == "":
        print("Tên tài khoản không được rỗng")
        return

    normalized = "@" + user.lower()
    print("Tên ban đầu:", user)
    print("Tên chuẩn hóa:", normalized)


# ------------------------------
# Kiểm tra hashtag
# ------------------------------
def validate_hashtag(tag):
    if tag == "":
        return "Hashtag không được rỗng"

    if not tag.startswith("#"):
        return "Hashtag phải bắt đầu bằng ký tự #"

    if " " in tag:
        return "Hashtag không được chứa khoảng trắng"

    if len(tag) < 2:
        return "Hashtag phải có ít nhất 2 ký tự"

    for char in tag[1:]:
        if not (char.isalnum() or char == "_"):
            return "Hashtag chỉ được chứa chữ, số hoặc dấu gạch dưới"

    return "valid"


# ------------------------------
# Chức năng 3
# ------------------------------
def check_hashtag():
    global hashtags

    tag = input("Nhập hashtag cần kiểm tra: ").strip()

    result = validate_hashtag(tag)

    if result == "valid":
        print("Hashtag hợp lệ")
        hashtags.append(tag)
        print("Đã thêm vào danh sách hashtag")
    else:
        print(result)


# ------------------------------
# Chức năng 4
# ------------------------------
def search_and_replace():
    global description

    if description == "":
        print("Chưa có mô tả video để xử lý")
        return

    keyword = input("Nhập từ khóa cần tìm: ").strip()
    replacement = input("Nhập từ khóa thay thế: ").strip()

    if keyword in description:
        count = description.count(keyword)
        description = description.replace(keyword, replacement)

        print("Mô tả sau thay thế:")
        print(description)
        print("Số lần xuất hiện:", count)
    else:
        print("Không tìm thấy từ khóa trong mô tả")


# ------------------------------
# Chương trình chính
# ------------------------------
while True:
    show_menu()

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:
        input_and_report()

    elif choice == 2:
        normalize_username()

    elif choice == 3:
        check_hashtag()

    elif choice == 4:
        search_and_replace()

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5")
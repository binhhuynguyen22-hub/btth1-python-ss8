#phân tích
# input
# tên tài khoản tiktok dùng str
# tiêu đề video dùng str
# mô tả video dùng str
# danh sách hashtag

# Output
#chức năng 1
# Username sau khi xóa khoảng trắng đầu/cuối
# Tiêu đề sau khi chuẩn hóa viết hoa chữ cái đầu
# Mô tả sau chuẩn hóa
# Độ dài mô tả
# Số lượng từ trong mô tả
# Danh sách hashtag
# Số lượng hashtag
# Mô tả chữ thường
# Mô tả chữ hoa

#chức năng 2
# Thêm ký tự @
# Chuyển toàn bộ sang chữ thường

# chức năng 3
# Nếu hợp lệ: in Hashtag hợp lệ

# Nếu không hợp lệ:
# Báo lỗi cụ thể:
# Không bắt đầu bằng #
# Có khoảng trắng
# Quá ngắn
# Chứa ký tự đặc biệt không hợp lệ
# Rỗng

# chức năng 4
# Nếu tìm thấy:
# Mô tả sau thay thế
# Số lần xuất hiện
# Nếu không tìm thấy:
# Thông báo phù hợp

# chức năng 5
# thoát chương trình

# username = ""
# title = ""
# description = ""
# hashtags = ""

while True:

    print("\n+================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK        |")
    print("+================================================+")
    print("| 1. Nhập và phân tích thông tin video           |")
    print("| 2. Chuẩn hóa tên tài khoản                     |")
    print("| 3. Kiểm tra tính hợp lệ của hashtag            |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả    |")
    print("| 5. Thoát chương trình                          |")
    print("+================================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    match choice:

        case 1:

            username = input("Nhập tên tài khoản: ").strip()
            title = input("Nhập tiêu đề video: ").strip().title()
            description = input("Nhập mô tả video: ").strip()
            hashtags = input("Nhập danh sách hashtag: ").strip()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue

            if description == "":
                print("Mô tả video không được rỗng")
                continue

            hashtag_count = 0

            for item in hashtags.split(","):

                if item.strip() != "":
                    hashtag_count += 1

            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print(f"Tên tài khoản: {username}")
            print(f"Tiêu đề video: {title}")
            print(f"Mô tả video: {description}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Số lượng từ: {len(description.split())}")
            print(f"Danh sách hashtag: {hashtags}")
            print(f"Số lượng hashtag: {hashtag_count}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")

        case 2:

            if username == "":
                print("Chưa có dữ liệu tài khoản")
                continue

            username = username.lower()

            if not username.startswith("@"):
                username = "@" + username

            print(f"Tài khoản chuẩn hóa: {username}")

        case 3:

            hashtag = input("Nhập hashtag: ").strip()

            if hashtag == "":
                print("Hashtag không được rỗng")

            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng #")

            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")

            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")

            else:

                valid = True

                for char in hashtag[1:]:

                    if not (char.isalnum() or char == "_"):
                        valid = False
                        break

                if valid:

                    print("Hashtag hợp lệ")

                    if hashtags == "":
                        hashtags = hashtag
                    else:
                        hashtags = hashtags + ", " + hashtag

                    print("Đã thêm hashtag")

                else:
                    print("Hashtag chỉ chứa chữ, số hoặc _")

        case 4:

            if description == "":
                print("Chưa có mô tả video")
                continue

            old_word = input("Nhập từ khóa cần tìm: ").strip()

            new_word = input("Nhập từ khóa thay thế: ").strip()

            if old_word in description:

                print(f"Số lần xuất hiện: {description.count(old_word)}")

                description = description.replace(old_word, new_word)

                print("Mô tả sau thay thế:")

                print(description)

            else:
                print("Không tìm thấy từ khóa")

        case 5:

            print("Thoát chương trình")

            break

        case _:

            print("Lựa chọn không hợp lệ")
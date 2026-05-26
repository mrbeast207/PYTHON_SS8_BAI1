current_username = ""
current_title = ""
current_description = ""
current_hashtags = ""  

while True:
    print("\n==================================================")
    print("HỆ THỐNG KIỂM DUYỆT & CHUẨN HÓA NỘI DUNG TIKTOK")
    print("==================================================")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ và thêm mới")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("--------------------------------------------------")

    user_choice = input("Vui lòng chọn chức năng (1-5): ").strip()

    if not user_choice.isdigit():
        print(" Lỗi: Lựa chọn không hợp lệ, phải là số nguyên!")
        continue

    choice = int(user_choice)

    if choice < 1 or choice > 5:
        print(" Lỗi: Vui lòng nhập số trong khoảng từ 1 đến 5.")
        continue
    if choice == 5:
        print("Thoát chương trình.")
        break

    if choice == 1:
        print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU & THỐNG KÊ ---")
        raw_username = input("Nhập tên tài khoản người đăng: ")
        raw_title = input("Nhập tiêu đề video: ")
        raw_desc = input("Nhập mô tả video: ")
        raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        if raw_username.strip() == "":
            print(" Lỗi: Tên tài khoản không được rỗng.")
            continue

        if raw_desc.strip() == "":
            print(" Lỗi: Mô tả video không được rỗng.")
            continue

        current_username = raw_username.strip()
        current_title = raw_title.strip().title()
        current_description = raw_desc.strip()

        temp_tags = raw_hashtags.strip()
        current_hashtags = temp_tags.replace(" ", "").replace(",", ", ")

        desc_length = len(current_description)
        space_count = current_description.count(" ")
        desc_word_count = space_count + 1 if desc_length > 0 else 0

        hashtag_count = current_hashtags.count("#")

        # In báo cáo thống kê dữ liệu
        print("\n BÁO CÁO THỐNG KÊ:")
        print(f"• Tên tài khoản: {current_username}")
        print(f"• Tiêu đề (Chuẩn hóa): {current_title}")
        print(f"• Mô tả (Chuẩn hóa): {current_description}")
        print(f"• Độ dài mô tả: {desc_length} ký tự")
        print(f"• Số lượng từ trong mô tả: {desc_word_count}")
        print(f"• Danh sách hashtag: {current_hashtags}")
        print(f"• Số lượng hashtag: {hashtag_count}")
        print(f"• Mô tả chữ thường: {current_description.lower()}")
        print(f"• Mô tả chữ hoa: {current_description.upper()}")

    elif current_username == "":
        print(" Cảnh báo: Bạn cần nhập dữ liệu ở Chức năng 1 trước!")
        continue

    elif choice == 2:
        print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN ---")
        print(f"• Tên tài khoản ban đầu: {current_username}")
        standardized_name = "@" + current_username.lower()
        print(f" Tên tài khoản sau chuẩn hóa: {standardized_name}")

    elif choice == 3:
        print("\n--- CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ ---")
        hashtag_input = input("Nhập một hashtag cần kiểm tra: ").strip()

        is_valid = True
        error_msg = ""

        if len(hashtag_input) == 0:
            is_valid = False
            error_msg = "Hashtag không được rỗng."

        elif not hashtag_input.startswith("#"):
            is_valid = False
            error_msg = "Hashtag phải bắt đầu bằng ký tự #."
        elif " " in hashtag_input:
            is_valid = False
            error_msg = "Hashtag không được chứa khoảng trắng."
      
        elif len(hashtag_input) < 2:
            is_valid = False
            error_msg = "Hashtag phải có ít nhất 2 ký tự."

        else:
           
            for i in range(1, len(hashtag_input)):
                char = hashtag_input[i]
                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    error_msg = "Hashtag chỉ chứa chữ cái, chữ số hoặc dấu gạch dưới sau dấu #."
                    break

        if is_valid:
            print("Hashtag hợp lệ")
        
            if current_hashtags == "":
                current_hashtags = hashtag_input
            else:
                current_hashtags = current_hashtags + ", " + hashtag_input
            print(f" Chuỗi hashtag hiện tại: {current_hashtags}")
        else:
            print(f" Không hợp lệ. Lý do: {error_msg}")

    elif choice == 4:
        print("\n--- CHỨC NĂNG 4: TÌM KIẾM & THAY THẾ TỪ KHÓA ---")
        print(f"• Mô tả hiện tại: {current_description}")

        find_word = input("Nhập từ khóa cần tìm: ")
        replace_word = input("Nhập từ khóa thay thế: ")

        if find_word in current_description:
            count_appear = current_description.count(find_word)
            current_description = current_description.replace(find_word, replace_word)

            print(" Mô tả sau khi thay thế: ", current_description)
            print(f"Số lần từ khóa xuất hiện: {count_appear}")
        else:
            print(f"Không tìm thấy từ khóa '{find_word}' trong mô tả.")
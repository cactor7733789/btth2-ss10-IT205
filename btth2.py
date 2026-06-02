playlist = []

while True:
    print("""
========== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC ==========
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
===========================================================
""")

    choice = input("Nhập lựa chọn của bạn: ")

    # Kiểm tra lựa chọn menu chính có phải số nguyên không
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue

    match choice:
        case "1":
            while True:
                print("""
----- THÊM BÀI HÁT VÀO DANH SÁCH PHÁT -----
1. Thêm bài hát vào cuối danh sách
2. Chèn bài hát vào vị trí bất kỳ
3. Quay lại menu chính
--------------------------------------------
""")

                add_choice = input("Nhập lựa chọn của bạn: ")

                if not add_choice.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    continue

                match add_choice:
                    case "1":
                        song_name = input("Nhập tên bài hát: ").strip()

                        playlist.append(song_name)

                        print("Đã thêm bài hát thành công!")
                        print("Số lượng bài hát hiện tại:", len(playlist))

                    case "2":
                        song_name = input("Nhập tên bài hát: ").strip()
                        position_input = input("Nhập vị trí muốn chèn: ")

                        if not position_input.isdigit():
                            print("Vị trí không hợp lệ.")
                            continue

                        position = int(position_input)

                        # Người dùng nhập vị trí bắt đầu từ 1
                        # Với insert, vị trí hợp lệ là từ 1 đến len(playlist) + 1
                        if position < 1 or position > len(playlist) + 1:
                            print("Vị trí không hợp lệ.")
                        else:
                            index = position - 1
                            playlist.insert(index, song_name)

                            print("Đã thêm bài hát thành công!")
                            print("Số lượng bài hát hiện tại:", len(playlist))

                    case "3":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n----- DANH SÁCH PHÁT HIỆN TẠI -----")
                for index, song in enumerate(playlist, start=1):
                    print(str(index) + ". " + song)

        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                while True:
                    print("""
----- XÓA BÀI HÁT KHỎI DANH SÁCH -----
1. Xóa bài hát theo tên
2. Xóa bài hát theo vị trí
3. Quay lại menu chính
---------------------------------------
""")

                    delete_choice = input("Nhập lựa chọn của bạn: ")

                    if not delete_choice.isdigit():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        continue

                    match delete_choice:
                        case "1":
                            song_name = input("Nhập tên bài hát muốn xóa: ").strip()

                            # remove() sẽ lỗi nếu bài hát không tồn tại
                            # Vì vậy cần kiểm tra bằng in trước
                            if song_name in playlist:
                                playlist.remove(song_name)
                                print("Đã xóa bài hát", song_name, "khỏi danh sách")
                            else:
                                print("Không tìm thấy bài hát trong danh sách phát.")

                        case "2":
                            position_input = input("Nhập vị trí bài hát muốn xóa: ")

                            if not position_input.isdigit():
                                print("Vị trí không hợp lệ.")
                                continue

                            position = int(position_input)

                            if position < 1 or position > len(playlist):
                                print("Vị trí không hợp lệ.")
                            else:
                                index = position - 1
                                deleted_song = playlist.pop(index)

                                print("Đã xóa bài hát", deleted_song, "khỏi danh sách")

                        case "3":
                            break

                        case _:
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                while True:
                    print("""
----- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH -----
1. Sắp xếp danh sách theo bảng chữ cái
2. Nghe thử 3 bài hát đầu tiên
3. Quay lại menu chính
--------------------------------------------
""")

                    extract_choice = input("Nhập lựa chọn của bạn: ")

                    if not extract_choice.isdigit():
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                        continue

                    match extract_choice:
                        case "1":
                            playlist.sort()

                            print("Đã sắp xếp danh sách theo bảng chữ cái.")
                            print("Danh sách phát sau khi sắp xếp:")

                            for index, song in enumerate(playlist, start=1):
                                print(str(index) + ". " + song)

                        case "2":
                            print("3 bài hát đầu tiên trong danh sách phát:")

                            first_three_songs = playlist[:3]

                            for index, song in enumerate(first_three_songs, start=1):
                                print(str(index) + ". " + song)

                        case "3":
                            break

                        case _:
                            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
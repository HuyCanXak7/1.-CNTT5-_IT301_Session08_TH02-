
from xem_tiep import ContinueList


def main():
    playlist = ContinueList()

    print("===== FPT PLAY - XEM TIẾP =====")

    while True:
        print("1. Xem danh sách")
        print("2. Mở một chương trình")
        print("3. Xem tiếp")
        print("4. Đánh dấu đã xem xong")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(playlist.to_text())
            print(f"Có {playlist.count()} chương trình")

        elif choice == "2":
            name = input("Tên chương trình: ").strip()

            if not name or len(name) > 40:
                print("Tên chương trình không hợp lệ.")
                continue

            removed = playlist.watch(name)
            print(f"Đang xem: {name}.")

            if removed:
                print(f"Đã bỏ chương trình cũ nhất: {removed}.")

        elif choice == "3":
            name = playlist.next_watch()

            if name is None:
                print("Danh sách Xem tiếp đang trống.")
            else:
                print(f"Đang xem: {name}.")

        elif choice == "4":
            name = input("Tên chương trình đã xem xong: ").strip()

            if not name or len(name) > 40:
                print("Tên chương trình không hợp lệ.")
            elif playlist.finish(name):
                print(f"Đã xóa chương trình: {name}.")
            else:
                print("Không tìm thấy chương trình.")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()

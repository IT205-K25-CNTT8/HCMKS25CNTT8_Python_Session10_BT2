playlist = []

while True:
    print("\n===== MENU =====")
    print("1. Them bai hat")
    print("2. Xem danh sach")
    print("3. Xoa bai hat")
    print("4. Sap xep / Trich xuat")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")
    if not choice.isdigit():
        print("Lua chon khong hop le!")
        continue
    choice = int(choice)

    if choice == 1:
        print("\n1. Them vao cuoi")
        print("2. Chen vao vi tri")
        sub_choice = input("Chon: ")
        if not sub_choice.isdigit():
            print("Nhap sai!")
            continue

        sub_choice = int(sub_choice)
        song_name = input("Nhap ten bai hat: ")

        if sub_choice == 1:
            playlist.append(song_name)
            print("Da them!")
            print("So bai hat:", len(playlist))
        elif sub_choice == 2:
            index = input("Nhap vi tri: ")
            if not index.isdigit():
                print("Vi tri khong hop le!")
                continue

            index = int(index)

            if index < 1 or index > len(playlist) + 1:
                print("Vi tri khong hop le!")
                continue
            playlist.insert(index - 1, song_name)
            print("Da chen!")
            print("So bai hat:", len(playlist))

    elif choice == 2:
        if len(playlist) == 0:
            print("Danh sach trong!")
            continue
        print("\n--- DANH SACH ---")
        for i in range(len(playlist)):
            print(i + 1, ".", playlist[i])

        print("Tong so bai hat:", len(playlist))

    elif choice == 3:
        if len(playlist) == 0:
            print("Danh sach trong!")
            continue

        print("\n1. Xoa theo ten")
        print("2. Xoa theo vi tri")

        sub_choice = input("Chon: ")

        if not sub_choice.isdigit():
            print("Nhap sai!")
            continue

        sub_choice = int(sub_choice)

        if sub_choice == 1:
            song_name = input("Nhap ten bai hat: ")
            found = False

            for song in playlist:
                if song == song_name:
                    playlist.remove(song)
                    found = True
                    print("Da xoa bai hat", song_name)
                    break

            if not found:
                print("Khong tim thay!")

        elif sub_choice == 2:
            index = input("Nhap vi tri: ")

            if not index.isdigit():
                print("Vi tri khong hop le!")
                continue

            index = int(index)

            if index < 1 or index > len(playlist):
                print("Vi tri khong hop le!")
                continue

            removed_song = playlist.pop(index - 1)
            print("Da xoa bai hat", removed_song)

    elif choice == 4:
        if len(playlist) == 0:
            print("Danh sach trong!")
            continue
        print("\n1. Sap xep A-Z")
        print("2. Nghe thu 3 bai dau")

        sub_choice = input("Chon: ")

        if not sub_choice.isdigit():
            print("Nhap sai!")
            continue
        sub_choice = int(sub_choice)
        if sub_choice == 1:
            playlist.sort()
            print("Da sap xep!")
        elif sub_choice == 2:
            print("\n--- 3 bai dau ---")
            limit = 3
            if len(playlist) < 3:
                limit = len(playlist)
            for i in range(limit):
                print(i + 1, ".", playlist[i])

    elif choice == 5:
        print("Tam biet!")
        break
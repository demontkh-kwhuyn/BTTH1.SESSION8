mo_ta = ""
ds_hashtag = ""

while True:
    print("")
    print("========================================")
    print("MENU QUAN LY TIKTOK")
    print("1. Nhap thong tin video")
    print("2. Chuan hoa tai khoan")
    print("3. Them hashtag")
    print("4. Thay the tu khoa")
    print("5. Thoat")
    print("========================================")

    chon = input("Chon chuc nang (1-5): ").strip()

    # Kiem tra menu co phai la so hop le khong
    if chon != "1" and chon != "2" and chon != "3" and chon != "4" and chon != "5":
        print("Loi: Lua chon khong hop le, vui long nhap tu 1 den 5.")
        continue

    if chon == "1":
        print("--- BAN CHON CHUC NANG 1 ---")
        
        tai_khoan = input("Nhap ten tai khoan: ").strip()
        if tai_khoan == "":
            print("Loi: Tai khoan khong duoc de trong.")
            continue

        tieu_de = input("Nhap tieu de video: ").strip()
        
        mo_ta = input("Nhap mo ta video: ").strip()
        if mo_ta == "":
            print("Loi: Mo ta khong duoc de trong.")
            continue

        ds_hashtag = input("Nhap cac hashtag (cach nhau bang dau phay): ").strip()

        # Chuan hoa thong tin bang cach xoa khoang trang hai dau
        tk_chuan = tai_khoan.strip()
        td_chuan = tieu_de.title()
        mt_chuan = mo_ta.strip()
        
        # Xoa khoang trang thua quanh dau phay
        ht_chuan = ds_hashtag.replace(" ,", ",").replace(", ", ",")

        # Dem so ky tu va so tu bang cac lenh co ban
        so_ky_tu = len(mt_chuan)
        so_tu = len(mt_chuan.split())
        
        # Tinh so hashtag dua tren so dau phay
        if ht_chuan == "":
            so_hashtag = 0
        else:
            so_hashtag = ht_chuan.count(",") + 1

        print("--- KET QUA THONG KE ---")
        print("Tai khoan:", tk_chuan)
        print("Tieu de:", td_chuan)
        print("Mo ta:", mt_chuan)
        print("Do jia mo ta:", so_ky_tu)
        print("So luong tu:", so_tu)
        print("Danh sach hashtag:", ht_chuan)
        print("So luong hashtag:", so_hashtag)
        print("Chu thuong:", mt_chuan.lower())
        print("Chu hoa:", mt_chuan.upper())

    elif chon == "2":
        print("--- BAN CHON CHUC NANG 2 ---")
        tk_nhap = input("Nhap ten tai khoan de chuan hoa: ").strip()

        if tk_nhap == "":
            print("Loi: Khong duoc de trong.")
            continue

        tk_moi = "@" + tk_nhap.lower()
        print("Tai khoan ban dau:", tk_nhap)
        print("Tai khoan sau chuan hoa:", tk_moi)

    elif chon == "3":
        print("--- BAN CHON CHUC NANG 3 ---")
        tag = input("Nhap vao 1 hashtag: ").strip()

        if tag == "":
            print("Loi: Khong duoc de trong.")
        elif not tag.startswith("#"):
            print("Loi: Phai bat dau bang dau #")
        elif len(tag) < 2:
            print("Loi: Phai co it nhat 2 ky tu.")
        elif " " in tag:
            print("Loi: Khong duoc chua khoang trang.")
        else:
            # Dung vong lap for co ban de kiem tra tung ky tu
            hop_le = True
            chu_oi = tag[1:]
            
            for k in chu_oi:
                if not (k.isalnum() or k == "_"):
                    hop_le = False

            if hop_le == True:
                print("Ket qua: Hashtag hop le.")
                
                # Noi chuoi hashtag moi vao chuoi cu
                if ds_hashtag == "":
                    ds_hashtag = tag
                else:
                    ds_hashtag = ds_hashtag + "," + tag

                print("Danh sach hashtag hien tai:", ds_hashtag)
            else:
                print("Loi: Hashtag chi duoc chua chu, so hoac dau gach duoi.")

    elif chon == "4":
        print("--- BAN CHON CHUC NANG 4 ---")
        if mo_ta == "":
            print("Loi: Chưa co mo ta video. Vui long chon chuc nang 1 truoc.")
            continue

        tu_tim = input("Nhap tu can tim: ").strip()
        tu_thay = input("Nhap tu thay the: ").strip()

        if tu_tim in mo_ta:
            dem_so_lan = mo_ta.count(tu_tim)
            mo_ta_moi = mo_ta.replace(tu_tim, tu_thay)
            
            print("So lan tu xuat hien:", dem_so_lan)
            print("Mo ta moi sau khi thay the:", mo_ta_moi)
            
            # Luu lai mo ta moi vao he thong
            mo_ta = mo_ta_moi
        else:
            print("Ket qua: Khong tim thay tu khoa nay.")

    elif chon == "5":
        print("Thoat chuong trinh. Tam biet!")
        break

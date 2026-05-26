raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    chon = input("Nhập lựa chọn của bạn (1-4): ")

    if chon == "1":
        print("\nChuỗi dữ liệu gốc là:")
        print(raw_input)

    elif chon == "2":

        tach = raw_input.split(";")

        ho_ten = tach[0].strip()
        nam_sinh = tach[1].strip()

        ho_ten = ho_ten.title()

        tuoi = 2026 - int(nam_sinh)

        print("\n--- THÔNG TIN SAU KHI CHUẨN HÓA ---")
        print("Họ tên:", ho_ten)
        print("Năm sinh:", nam_sinh)
        print("Tuổi:", tuoi)

    elif chon == "3":

        tach = raw_input.split(";")

        ho_ten = tach[0].strip().title()
        nam_sinh = tach[1].strip()

        ten_list = ho_ten.split()

        ho = ten_list[0]
        ten = ten_list[-1]

        chu_cai_dem = ten_list[1][0]

        email = ho[0].lower() + chu_cai_dem.lower() + ten.lower() + "@company.com"

        ma_id = ten.upper() + nam_sinh[-2:]

        print("\n================================")
        print("         THẺ THÀNH VIÊN")
        print("================================")
        print(f"Họ tên : {ho_ten}")
        print(f"Mã ID  : {ma_id}")
        print(f"Email  : {email}")
        print("================================")

    elif chon == "4":
        print("\nTạm biệt!")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")



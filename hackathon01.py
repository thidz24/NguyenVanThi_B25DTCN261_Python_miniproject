danh_sach_cau_thu = [
    {
        'id':'CT007',
        'name':'Messi',
        'number_match':10,
        'number_goal':40,
        'number_assist':20,
        'avg':150,
        'title':"Ngôi sao đẳng cấp"
    }
]

def kiem_tra_danh_sach(danh):
    if danh == "":
        return False
def kiem_tra_ma(danh):
    if danh == "":
        return False
    for i in danh_sach_cau_thu:
        if i["id"] == danh:
            return False
def phan_loai_phong_do(danh):
    if danh >= 50:
        return "Ngôi sao đẳng cấp"
    elif danh >= 30:
        return "Trụ cột đội bóng"
    elif danh >= 15:
        return "Dự bị chiến lược"
    else:
        return "Cần thanh lý / Cho mượn"
def kiem_tra_ten(danh):
    if danh == "":
        return False
def kiem_tra_so_tran(danh):
    if danh < 0 or danh > 50:
        return False
def kiem_tra_GA(G,A):
    if G < 0:
        return False
    if A < 0:
        return False
def hien_thi_danh_sach(danh):
    kiem_tra_danh_sach(danh_sach_cau_thu)
    print("--- DANH SÁCH CẦU THỦ ---")
    print("-" * 150)
    print(
        f"{'Mã Cầu Thủ':<6} |"
        f"{'Họ vầ Tên':<25} |"
        f"{'Số trận thi đấu':<15} |"
        f"{'Số bàn thắng ghi được':<17} |"
        f"{'Số đường kiến tạo':<16} |"
        f"{'Điểm hiệu xuất':<14} |"
        f"{'Phân loại phong độ':<16} |"
    )
    print("-" * 150)
    for i in danh_sach_cau_thu:
        ma = i['id']
        ten = i['name']
        so_tran = i['number_match']
        ban_thang = i['number_goal']
        kien_tao = i['number_assist']
        hieu_suat = so_tran + (ban_thang * 2) + (kien_tao * 3)
        phong_do = phan_loai_phong_do(hieu_suat)
        print(
            f"{ma:<6} |"
            f"{ten:<25} |"
            f"{so_tran:<15} |"
            f"{ban_thang:<17} |"
            f"{kien_tao:<16} |"
            f"{hieu_suat:<14} |"
            f"{phong_do:<16} |"
        )
def tiep_nhan_cau_thu(danh):
    while True:
        nhap_ma = input("Nhập mã cầu thủ: ").strip().upper()
        if kiem_tra_ma(nhap_ma):
            print("Mã chưa đúng")
        else:
            break
    while True:
        nhap_ten = input("Nhập tên cầu thủ: ").strip().title()
        if kiem_tra_ten(nhap_ten):
            print("Tên cầu thủ không được để trống")
        else:
            break
    while True:
        nhap_tran_dau = int(input("Nhập số trận đấu"))
        if kiem_tra_so_tran(nhap_tran_dau):
            print("Nhập chưa đúng")
        else:
            break
    while True:
        nhap_ban_thang = int(input("Nhập số bàn thắng: "))
        nhap_kien_tao = int(input("Nhập số kiến tạo: "))
        if kiem_tra_GA(nhap_ban_thang,nhap_kien_tao):
            print("Nhập chưa đúng")
        else:
            break
    hieu_suat = nhap_tran_dau + (nhap_ban_thang *2) + (nhap_kien_tao *3)
    danh_hieu = phan_loai_phong_do(hieu_suat)
    sv = {
            'id':nhap_ma,
            'name':nhap_ten,
            'number_match':nhap_tran_dau,
            'number_goal':nhap_ban_thang,
            'number_assist':nhap_kien_tao,
            'avg':hieu_suat,
            'title':danh_hieu
    }
    danh_sach_cau_thu.append(sv)
    print("Thêm thành công!")
def xao_cau_thu(danh):
    while True:
        nhap_ma = input("Nhập mã cầu thủ muốn xóa: ").strip().upper()
        if nhap_ma == "":
            print("Mã không được để trống")
        for i in danh_sach_cau_thu:
            if i['id'] == nhap_ma:
                confirm = input("Bạn có chắc muốn xóa cầu thủ này không(Y/N): ").strip().upper()
                if confirm == "Y":
                    danh_sach_cau_thu.pop(nhap_ma)
                    print("Xóa thành công!")
                    break
                elif confirm == "N":
                    print("Xác nhận giữ lại cầu thủ!")
                    break
                else:
                    print("Nhập chưa đúng định dạng")
def Tim_kiem_cau_thu(danh):
    while True:
        nhap_ma = input("Nhập mã cầu thủ muốn tìm kiếm: ").strip().upper()
        if nhap_ma == "":
            print("Không được để trống!")
        else: 
            for i in danh_sach_cau_thu:
                if i['id'] == nhap_ma:
                    hien_thi_danh_sach(danh_sach_cau_thu)
            
            break
    while True:
        nhap_ten = input("Nhập tên cầu thủ: ").strip().title()
        if kiem_tra_ten(nhap_ten):
            print("Tên không được để trống")
        else:
            for i in danh_sach_cau_thu:
                if i['name'] == nhap_ten:
                    hien_thi_danh_sach(danh_sach_cau_thu)
            
            break
def cap_nhat_thong_tin(danh):
    while True:
            nhap_ma = input("Nhập mã cầu thủ muốn xóa: ").strip().upper()
            if nhap_ma == "":
                print("Mã không được để trống")
            for i in danh_sach_cau_thu:
                if i['id'] == nhap_ma:
                    while True:
                        nhap_ten = input("Nhập tên cầu thủ: ").strip().title()
                        if kiem_tra_ten(nhap_ten):
                            print("không được để trống")
                        else:
                            i['name'] = nhap_ten
                            break
                    while True:
                        nhap_tran_dau = int(input("Nhập số trận đấu"))
                        if kiem_tra_so_tran(nhap_tran_dau):
                            print("Nhập chưa đúng")
                        else:
                            i['number_match'] = nhap_tran_dau 
                            break
                    while True:
                        nhap_ban_thang = int(input("Nhập số bàn thắng: "))
                        nhap_kien_tao = int(input("Nhập số kiến tạo: "))
                        if kiem_tra_GA(nhap_ban_thang,nhap_kien_tao):
                            print("Nhập chưa đúng")
                        else:
                            nhap_ban_thang = i['number_goal']
                            nhap_kien_tao = i['number_assist']
                            break
                    hieu_suat = nhap_tran_dau + (nhap_ban_thang *2) + (nhap_kien_tao *3)
                    danh_hieu = phan_loai_phong_do(hieu_suat)
                    i['avg'] = hieu_suat
                    i['title'] = danh_hieu
def thong_ke_phan_loai(danh):
    a =0
    b=0
    c=0
    d=0
    for i in danh_sach_cau_thu:
        score = i['number_match'] + (i['number_goal'] *2) + (i['number_assist']*3)
        if score >= 50:
            a+=1
        elif score >= 30:
            b+=1
        elif score >= 15:
            c+=1
        else:
            d+=1
    print(f"""
Ngôi sao | Trụ Cột | Dự Bị | Cần Thanh Lý
{a}      | {b}     | {c}   | {d}        
""")

if __name__ == "__main__":
    while True:
        print("-" * 50)
        print("Quản Lý Cầu Thủ")
        print("-" * 50)
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Tiếp nhận cầu thủ")
        print("3. Cập nhật thông tin và chỉ số")
        print("4. Xóa cầu thủ (Thanh lý hợp đồng)")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thống kê phân loại phong độ")
        print("7. Thoát")
        print("-" * 50)
        choice = int(input("Mời bạn nhập chức năng (1-8): "))
        match choice:
            case 1:
                hien_thi_danh_sach(danh_sach_cau_thu)
            case 2:
                tiep_nhan_cau_thu(danh_sach_cau_thu)
            case 3:
                cap_nhat_thong_tin(danh_sach_cau_thu)
            case 4:
                xao_cau_thu(danh_sach_cau_thu)
            case 5:
                Tim_kiem_cau_thu(danh_sach_cau_thu)
            case 6:
                thong_ke_phan_loai(danh_sach_cau_thu)
            case 7:
                print("Tạm biệt! Cảm ơn bạn đã sử dụng...")
                break
            case _:
                print("Bạn đã nhập chưa đúng định dạng vui lòng nhập lại!")
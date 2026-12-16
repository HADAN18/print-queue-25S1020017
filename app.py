GIA_TRANG = 1600
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []


def gui_lenh_in(ma_sv, so_trang):
    # Kiem tra so trang
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    # Kiem tra sinh vien da co lenh cho
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    # Them lenh in vao cuoi hang doi
    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })

    return True


def xem_hang_doi():
    tong_so_trang = 0

    for i, lenh in enumerate(hang_doi, start=1):
        print("So thu tu:", i)
        print("Ma sinh vien:", lenh["ma_sv"])
        print("So trang:", lenh["so_trang"])
        print("--------------------")

        tong_so_trang += lenh["so_trang"]

    return tong_so_trang

def in_tiep():
    global giay_con

    if len(hang_doi) == 0:
        return -1

    lenh = hang_doi[0]

    if lenh["so_trang"] > giay_con:
        return -1

    hang_doi.pop(0)
    giay_con -= lenh["so_trang"]

    tien_in = lenh["so_trang"] * GIA_TRANG

    return tien_in


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")

    print("SV001 gui 5 trang:", gui_lenh_in("SV001", 5))
    print("SV002 gui 3 trang:", gui_lenh_in("SV002", 3))
    print("SV001 gui them 2 trang:", gui_lenh_in("SV001", 2))
    print("SV003 gui 25 trang:", gui_lenh_in("SV003", 25))

    print("\nDanh sach hang doi:")
    tong = xem_hang_doi()
    print("Tong so trang dang cho:", tong)

    print("\nThuc hien in:")
    tien = in_tiep()
    print("Tien in:", tien)
    print("Giay con lai:", giay_con)

    print("\nHang doi sau khi in:")
    xem_hang_doi()
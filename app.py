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
    pass


def in_tiep():
    pass


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
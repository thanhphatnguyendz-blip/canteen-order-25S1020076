
PHI_DONG_GOI = 7000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20}
]

gio_hang = {}

def them_vao_gio(ma_mon, so_luong):
    for m in mon:
        if m["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong

            if so_luong <= 0 or so_luong_moi > m["con_lai"]:
                return False

            gio_hang[ma_mon] = so_luong_moi
            return True

    return False

def xem_gio_hang():
    tong_tien = 0

    for m in mon:
        ma = m["ma"]

        if ma in gio_hang:
            so_luong = gio_hang[ma]
            thanh_tien = so_luong * m["gia"]

            print(m["ten"], so_luong, thanh_tien)
            tong_tien += thanh_tien

    return tong_tien

def thanh_toan(tien_khach_dua):
    tong_tien = xem_gio_hang() + PHI_DONG_GOI

    if not gio_hang or tien_khach_dua < tong_tien:
        return -1

    for m in mon:
        ma = m["ma"]

        if ma in gio_hang:
            m["con_lai"] -= gio_hang[ma]

    tien_thua = tien_khach_dua - tong_tien

    gio_hang.clear()

    return tien_thua

if __name__ == "__main__":
    print("Dat mon can tin")

    print(them_vao_gio("M01", 2))
    print(them_vao_gio("M03", 1))

    print("Tong tien:", xem_gio_hang())

    print("Tien thua:", thanh_toan(50000))

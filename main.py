
# CHUONG TRINH DAT MON CANTIN

def hien_thi_mon_an():
    print("\n===== DANH SACH MON AN =====")

    mon_an = {
        1: ("Com ga", 30000),
        2: ("Bun bo", 35000),
        3: ("Mi xao", 25000),
        4: ("Banh mi", 20000)
    }

    for ma, thong_tin in mon_an.items():
        print(ma, ".", thong_tin[0], "-", thong_tin[1], "VND")

def main():
    print("==============================")
    print("       CANTEEN ORDER")
    print("==============================")
    hien_thi_mon_an()

if __name__ == "__main__":
    main()
    if not mon_an:
        print("Hien chua co mon an!")
        return

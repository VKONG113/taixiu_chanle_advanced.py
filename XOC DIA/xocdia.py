from collections import defaultdict, deque
import os

# ============================================
# 🔮 XÓC ĐĨA DỰ ĐOÁN TỰ HỌC v1.0 (FULL STABLE)
# ============================================

KET_QUA_HOP_LE = ["C", "L", "3T", "3Đ", "4T", "4Đ", "2T"]
DATA_FILE = "xocdia_data.txt"

def chuan_hoa(kq: str) -> str:
    """Chuyển ký hiệu nhập thành dạng chuẩn."""
    kq = kq.strip().upper()
    # Xử lý các ký hiệu có 'Đ'
    if kq in ["3D", "4D"]:
        kq = kq.replace("D", "Đ")
    return kq

def ve_bieu_do(xs):
    """Vẽ biểu đồ xác suất theo dạng thanh."""
    print("\n📊 BIỂU ĐỒ XÁC SUẤT:")
    for kq, val in xs.items():
        bar = "#" * int(val * 40)
        print(f"{kq:<3} | {bar:<40} {val*100:>5.2f}%")

def luu_du_lieu(tan_suat):
    """Lưu dữ liệu tần suất ra file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        for kq, val in tan_suat.items():
            f.write(f"{kq} {val}\n")

def tai_du_lieu():
    """Tải dữ liệu tần suất đã lưu."""
    tan_suat = defaultdict(int)
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    kq, val = line.strip().split()
                    tan_suat[kq] = int(val)
                except:
                    pass
    return tan_suat

def du_doan_xoc_dia():
    print("=== 🔮 XÓC ĐĨA DỰ ĐOÁN TỰ HỌC (FULL STABLE v1.0) ===")
    print("Ký hiệu: C, L, 3T, 3Đ, 4T, 4Đ, 2T (viết hoa/thường đều được)")
    print("➡️ Lệnh:")
    print("   D = đúng (xác nhận dự đoán đúng, học lại & dự đoán tiếp)")
    print("   S = sai  (xác nhận sai, nhập kết quả thật & học lại)")
    print("   Q = thoát\n")

    # Tải dữ liệu đã lưu
    tan_suat = tai_du_lieu()
    lich_su = deque(maxlen=100)
    tong_van = sum(tan_suat.values())
    du_doan_truoc = None

    print(f"📂 Đã tải dữ liệu học được ({tong_van} lượt trước đó).\n")

    while True:
        try:
            cmd = input("🎲 Nhập kết quả hoặc lệnh: ").strip()
        except EOFError:
            print("\n👋 Kết thúc chương trình.")
            break

        if not cmd:
            continue

        cmd_up = cmd.upper()

        # Thoát
        if cmd_up == "Q":
            print("\n💾 Đang lưu dữ liệu học...")
            luu_du_lieu(tan_suat)
            print("✅ Đã lưu. Tạm biệt!")
            break

        # Xác nhận đúng
        elif cmd_up == "D":
            if du_doan_truoc:
                tan_suat[du_doan_truoc] += 2
                tong_van = sum(tan_suat.values())
                print(f"✅ Dự đoán đúng ({du_doan_truoc})! Hệ thống học lại.\n")
            else:
                print("⚠️ Chưa có dự đoán trước.\n")

        # Xác nhận sai
        elif cmd_up == "S":
            if du_doan_truoc:
                thuc_te = input("❌ Nhập kết quả thật: ").strip()
                thuc_te = chuan_hoa(thuc_te)
                if thuc_te not in KET_QUA_HOP_LE:
                    print("⚠️ Ký hiệu thật không hợp lệ.\n")
                    continue
                tan_suat[du_doan_truoc] = max(0, tan_suat[du_doan_truoc] - 1)
                tan_suat[thuc_te] += 2
                tong_van = sum(tan_suat.values())
                print(f"📚 Học lại hoàn tất (thực tế: {thuc_te}).\n")
            else:
                print("⚠️ Chưa có dự đoán để học lại.\n")

        # Nhập kết quả thật
        else:
            kq = chuan_hoa(cmd)
            if kq not in KET_QUA_HOP_LE:
                print("⚠️ Ký hiệu không hợp lệ.\n")
                continue
            lich_su.append(kq)
            tan_suat[kq] += 1
            tong_van += 1
            print(f"📥 Ghi nhận kết quả: {kq}")

        # Cập nhật xác suất và dự đoán
        if tong_van > 0:
            xs = {kq: tan_suat[kq] / tong_van for kq in KET_QUA_HOP_LE}
            ve_bieu_do(xs)
            du_doan_truoc = max(xs, key=xs.get)
            print(f"\n🔮 DỰ ĐOÁN KẾ TIẾP: {du_doan_truoc}")
            print("=" * 50)

# Gọi chương trình
du_doan_xoc_dia()


import json
import os

# =====================================================
# 1. ĐƯỜNG DẪN
# =====================================================

THU_MUC = os.path.dirname(os.path.abspath(__file__))

DUONG_DAN_AI = os.path.join(THU_MUC, "data_ai.json")
DUONG_DAN_VAN = os.path.join(THU_MUC, "data_van.json")


# =====================================================
# 2. ĐỌC JSON
# =====================================================

def doc_json(duong_dan):
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Không tìm thấy: {duong_dan}")

    with open(duong_dan, "r", encoding="utf-8") as f:
        return json.load(f)


def doc_kho_ai():
    data = doc_json(DUONG_DAN_AI)

    if not isinstance(data, list):
        raise ValueError("data_ai.json phải là một danh sách.")

    return data


def doc_kho_van():
    data = doc_json(DUONG_DAN_VAN)

    if not isinstance(data, list):
        raise ValueError("data_van.json phải là một danh sách.")

    return data


# =====================================================
# 3. DANH SÁCH CHỦ ĐỀ
# =====================================================

def lay_danh_sach_chu_de():
    data = doc_kho_ai()

    return [
        chu_de["bai_hoc"]
        for chu_de in data
        if isinstance(chu_de, dict) and "bai_hoc" in chu_de
    ]


# =====================================================
# 4. DANH SÁCH TÁC PHẨM
# =====================================================

def lay_danh_sach_tac_pham(ten_chu_de):
    data = doc_kho_ai()

    for chu_de in data:
        if chu_de.get("bai_hoc") == ten_chu_de:
            return [
                tac_pham["ten_tac_pham"]
                for tac_pham in chu_de.get("tac_pham", [])
                if "ten_tac_pham" in tac_pham
            ]

    return []


# =====================================================
# 5. THÔNG TIN TÁC PHẨM
# =====================================================

def lay_thong_tin_tac_pham(ten_tac_pham, ten_chu_de=None):
    data = doc_kho_ai()

    for chu_de in data:

        if ten_chu_de is not None:
            if chu_de.get("bai_hoc") != ten_chu_de:
                continue

        for tac_pham in chu_de.get("tac_pham", []):

            if tac_pham.get("ten_tac_pham") == ten_tac_pham:
                return tac_pham

    return None


# =====================================================
# 6. DỮ LIỆU GỬI CHO AI TẠO CÂU HỎI
# =====================================================

def tao_du_lieu_cho_ai_tao_cau_hoi(
    ten_chu_de,
    ten_tac_pham=None
):
    data = doc_kho_ai()

    for chu_de in data:

        if chu_de.get("bai_hoc") != ten_chu_de:
            continue

        if ten_tac_pham:

            for tac_pham in chu_de.get("tac_pham", []):

                if tac_pham.get("ten_tac_pham") == ten_tac_pham:
                    return {
                        "bai_hoc": chu_de["bai_hoc"],
                        "tac_pham": tac_pham
                    }

            return None

        return {
            "bai_hoc": chu_de["bai_hoc"],
            "tac_pham": chu_de.get("tac_pham", [])
        }

    return None


# =====================================================
# 7. DANH SÁCH DẠNG BÀI CHẤM VĂN
# =====================================================

def lay_danh_sach_dang_bai():
    return doc_kho_van()


# =====================================================
# 8. KIỂM TRA KHO DỮ LIỆU
# =====================================================

def kiem_tra_kho_kien_thuc():
    try:
        data_ai = doc_kho_ai()
        data_van = doc_kho_van()

        print("=" * 50)
        print("KIỂM TRA KHO KIẾN THỨC TALETOWN")
        print("=" * 50)

        print(f"Số chủ đề: {len(data_ai)}")

        tong_tac_pham = 0

        for chu_de in data_ai:
            ten = chu_de.get("bai_hoc", "Chưa đặt tên")
            tac_pham = chu_de.get("tac_pham", [])

            tong_tac_pham += len(tac_pham)

            print(f"\n{ten}")
            print(f"  Số tác phẩm: {len(tac_pham)}")

        print(f"\nTổng số tác phẩm: {tong_tac_pham}")
        print(f"Số dạng bài chấm văn: {len(data_van)}")

        print("\nKHO DỮ LIỆU ĐÃ ĐỌC THÀNH CÔNG!")
        return True

    except Exception as e:
        print("\nLỖI KHO DỮ LIỆU:")
        print(e)
        return False


if __name__ == "__main__":
    kiem_tra_kho_kien_thuc()

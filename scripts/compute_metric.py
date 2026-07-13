# scripts/compute_metric.py
import numpy as np

def calculate_f2p_rate(y_before_fix, y_after_fix):
    """
    Tính toán Fail-to-Pass Rate (F2P).
    F2P định nghĩa là tỷ lệ các ca kiểm thử ban đầu thất bại (Fail) 
    nhưng sau khi hệ tác nhân xử lý cứu chữa thành công chuyển sang vượt qua (Pass).
    """
    before = np.array(y_before_fix)  # 0: Fail, 1: Pass
    after = np.array(y_after_fix)    # 0: Fail, 1: Pass
    
    # Lọc ra các case ban đầu bị lỗi (Fail = 0)
    initial_failures = (before == 0)
    total_initial_failures = np.sum(initial_failures)
    
    if total_initial_failures == 0:
        return 0.0
    
    # Đếm số case chuyển trạng thái từ 0 (Fail) thành 1 (Pass)
    recovered_cases = np.sum((before == 0) & (after == 1))
    
    f2p_rate = (recovered_cases / total_initial_failures) * 100
    return float(f2p_rate)

if __name__ == "__main__":
    print("=== Đang kiểm thử logic tính toán Metric F2P ===")
    # Dữ liệu giả định: 4 tác vụ lớn ban đầu lỗi. Sau cứu chữa, 2 tác vụ pass thành công.
    dummy_before = [0, 0, 0, 0, 1]
    dummy_after  = [1, 1, 0, 0, 1]
    
    score = calculate_f2p_rate(dummy_before, dummy_after)
    print(f"Kết quả F2P chạy thử nghiệm tính toán: {score}%")
    assert score == 50.0, "Thuật toán tính metric lỗi sai cấu trúc!"
    print(">>> GATE E4: PASSED SẮP SÀNG PHÂN TÍCH THỐNG KÊ! <<<")
import logging

# 1. Cấu hình Logging (Yêu cầu 1.0 điểm)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def get_shipping_rate(method: str, distance: int) -> float:
    """Trả về chi phí vận chuyển cơ sở dựa trên phương thức và khoảng cách"""
    
    # 2. Áp dụng kỹ thuật ném ngoại lệ (Yêu cầu 2.0 điểm)
    if distance <= 0:
        error_msg = f"Khoảng cách không hợp lệ: {distance}. Phải lớn hơn 0."
        logger.error(error_msg)
        raise ValueError(error_msg)
    
    # Logic tính toán phí (Đã sửa lỗi logic - Yêu cầu 2.0 điểm)
    rates = {
        "standard": 5.0,
        "express": 10.0
    }
    
    # Lấy giá dựa trên phương thức, mặc định là standard nếu không tìm thấy
    rate = rates.get(method.lower(), 5.0)
    return float(rate)

def calculate_final_shipping(weight: float, distance: int, method: str) -> float:
    """Tính toán tổng chi phí cuối cùng dựa trên trọng lượng và khoảng cách"""
    try:
        base_rate = get_shipping_rate(method, distance)
        
        # Công thức: Tổng phí = (Trọng lượng * Hệ số) + (Khoảng cách * Giá cơ bản)
        # Giả sử hệ số trọng lượng là 2.0
        total_cost = (weight * 2.0) + (distance * base_rate)
        
        logger.info(f"Tính toán thành công: Weight={weight}, Distance={distance}, Method={method}")
        logger.info(f"==> Tổng chi phí: {total_cost}")
        return total_cost
        
    except ValueError as e:
        logger.error(f"Thất bại khi tính toán phí vận chuyển: {e}")
        return 0.0

# --- KHỐI CHẠY CHƯƠNG TRÌNH (Dành cho việc Debug) ---
if __name__ == "__main__":
    print("--- BẮT ĐẦU KIỂM TRA HỆ THỐNG ---")
    
    # Case 1: Kiểm tra lỗi logic (Dữ liệu đúng)
    # Output kỳ vọng: (3.5 * 2.0) + (25 * 10.0) = 7.0 + 250.0 = 257.0
    calculate_final_shipping(3.5, 25, "express")
    
    print("-" * 30)
    
    # Case 2: Kiểm tra lỗi dữ liệu đầu vào (Khoảng cách âm)
    # Kỳ vọng: Sẽ nhảy vào khối raise ValueError và ghi log Error
    calculate_final_shipping(2.0, -5, "standard")
    
    print("--- KẾT THÚC KIỂM TRA ---")
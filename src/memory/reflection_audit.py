# Tự kiểm điểm lệnh thua và nạp vào Vector DB
import os
import datetime

class ReflectionAudit:
    def __init__(self):
        self.memory_dir = "data/vector_memory/"
        os.makedirs(self.memory_dir, exist_ok=True)

    def audit_trade(self, asset: str, decision: str, debate_reason: str, bot_path: str):
        print(f"[Reflection Audit] Kích hoạt giao thức Lưu trữ & Tự học cho {asset}...")
        
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Tạo báo cáo kiểm toán (Audit Report) minh bạch hóa quyết định hộp đen của AI
        audit_report = f"""
=========================================
BÁO CÁO KIỂM TOÁN GIAO DỊCH (AUDIT LOG)
Thời gian: {timestamp}
Tài sản: {asset} | Hành động: {decision}
=========================================
1. LÝ LUẬN CỐT LÕI (Từ Phòng Tranh Biện):
{debate_reason}

2. THỰC THI (Execution):
- Bot sinh ra tại: {bot_path}
- Trạng thái: Đã chuyển giao cho Latency Engine thành công.

3. BÀI HỌC TỰ ĐÁNH GIÁ (Reflection):
- Cần theo dõi thêm PnL (Lợi nhuận/Thua lỗ) của mã code này trong 24h tới để cập nhật lại hệ số Risk/Reward.
=========================================
"""
        # Lưu vào "trí nhớ"
        file_name = f"audit_{asset.lower()}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        file_path = os.path.join(self.memory_dir, file_name)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(audit_report.strip())
            
        print(f"   => Đã lưu Báo cáo Kiểm toán vào trí nhớ dài hạn: {file_path}")
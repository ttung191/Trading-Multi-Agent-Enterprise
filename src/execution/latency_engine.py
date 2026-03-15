# Môi trường chạy bot siêu tốc (không LLM)
import subprocess
import sys
import os

class LatencyEngine:
    def run_bot(self, bot_file_path: str):
        print(f"[Latency Engine] Nạp Bot vào bộ nhớ và kích hoạt: {bot_file_path}")
        print("-" * 40)
        
        # Tạo môi trường giả lập ép buộc hệ thống dùng chuẩn UTF-8 để in tiếng Việt
        my_env = os.environ.copy()
        my_env["PYTHONIOENCODING"] = "utf-8"
        
        # Cập nhật thêm env và encoding vào hàm subprocess
        result = subprocess.run(
            [sys.executable, bot_file_path], 
            capture_output=True, 
            text=True, 
            encoding="utf-8",
            env=my_env
        )
        
        # In ra cả kết quả thành công lẫn thông báo lỗi (nếu có)
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(f"[LỖI KHI CHẠY BOT]: {result.stderr.strip()}")
            
        print("-" * 40)
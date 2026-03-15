import os
import re
from google import genai
from dotenv import load_dotenv

# Load biến môi trường từ file .env
load_dotenv()

class BotCoderAgent:
    def __init__(self, model_name="gemini-2.5-flash"):
        self.model_name = model_name
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("[LỖI] Không tìm thấy GEMINI_API_KEY trong file .env!")
            
        self.client = genai.Client(api_key=api_key)

    def generate_execution_bot(self, asset: str, decision: str, tp: float, sl: float, size: float) -> str:
        print(f"[Bot Coder Agent] Kích hoạt LLM ({self.model_name}) để lập trình Bot thực thi cho {asset}...")
        
        # Prompt ép AI hóa thân thành Senior Quant Developer và viết code Python chuẩn chỉ
        prompt = f"""
        Bạn là một Senior Quant Developer. Hãy viết một đoạn mã Python ĐỘC LẬP để thực thi lệnh giao dịch trên sàn thông qua thư viện `ccxt`.
        
        Thông số lệnh đã được phê duyệt:
        - Cặp giao dịch: {asset}
        - Vị thế: {decision}
        - Khối lượng vốn: {size}%
        - Mức chốt lời (Take Profit): {tp}%
        - Mức cắt lỗ (Stop Loss): {sl}%
        
        Yêu cầu kỹ thuật BẮT BUỘC cho file code:
        1. Phải import `ccxt` và `time`.
        2. Khởi tạo sàn Binance ở chế độ PUBLIC (không truyền api_key hay secret): `exchange = ccxt.binance()`
        3. Dùng hàm `exchange.fetch_ticker('{asset}')` để lấy giá hiện tại của tài sản một cách công khai.
        4. In ra màn hình console bằng tiếng Việt các thông tin: Giá hiện tại đang là bao nhiêu, và hệ thống sẽ MÔ PHỎNG đặt lệnh {decision} với thông số SL/TP như trên.
        5. KHÔNG SỬ DỤNG hàm create_order (vì ta không có API Key sàn). Sử dụng try-except để bắt lỗi mạng.
        
        QUAN TRỌNG: CHỈ TRẢ VỀ DUY NHẤT MÃ PYTHON. Không giải thích, không dùng cú pháp markdown ```python. Bắt đầu ngay bằng chữ import.
        """

        try:
            # Gọi LLM sinh code
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
            
            bot_code = response.text.strip()
            
            # Làm sạch mã: Cắt bỏ các thẻ markdown ```python và ``` nếu LLM lỡ sinh ra
            bot_code = re.sub(r"^```python\n", "", bot_code)
            bot_code = re.sub(r"^```\n", "", bot_code)
            bot_code = re.sub(r"\n```$", "", bot_code)
            bot_code = bot_code.strip()
            
            # Xuất bản file code ra thư mục generated_bots
            bot_path = f"generated_bots/exec_{asset.lower()}_bot.py"
            with open(bot_path, "w", encoding="utf-8") as f:
                f.write(bot_code)
                
            print(f"   => Đã xuất bản mã nguồn Bot tại: {bot_path}")
            return bot_path
            
        except Exception as e:
            print(f"[Bot Coder Agent] LỖI KHI TẠO CODE: {e}")
            # Fallback an toàn: Nếu API lỗi, tự động tạo ra một bot cơ bản nhất
            return self._generate_fallback_bot(asset, decision, tp, sl, size)

    def _generate_fallback_bot(self, asset, decision, tp, sl, size) -> str:
        fallback_code = f"""
import time
print(">>> [FALLBACK BOT] Mất kết nối tới Coder Agent. Kích hoạt bot dự phòng.")
print(">>> Thực thi lệnh {decision} cho {asset} | Vốn: {size}% | TP: {tp}% | SL: {sl}%")
time.sleep(0.5)
print(">>> Đã ghi nhận lệnh an toàn vào hệ thống.")
"""
        bot_path = f"generated_bots/exec_{asset.lower()}_bot.py"
        with open(bot_path, "w", encoding="utf-8") as f:
            f.write(fallback_code.strip())
        return bot_path
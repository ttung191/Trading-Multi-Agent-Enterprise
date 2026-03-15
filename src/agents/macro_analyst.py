import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv
from configs.schemas import MarketAnalysis

# Load biến môi trường từ file .env
load_dotenv()

class MacroAnalystAgent:
    def __init__(self, model_name="gemini-2.5-flash"):
        self.model_name = model_name
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("[LỖI] Không tìm thấy GEMINI_API_KEY trong file .env!")
        
        # Khởi tạo Client theo chuẩn SDK google-genai mới nhất
        self.client = genai.Client(api_key=api_key)

    def analyze_market(self, asset: str, raw_news: str) -> MarketAnalysis:
        print(f"[Analyst Agent] Đang phân tích vĩ mô cho {asset} bằng {self.model_name}...")
        
        prompt = f"""
        Bạn là một chuyên gia phân tích vĩ mô và tiền điện tử xuất sắc thuộc một quỹ đầu tư định lượng.
        Hãy phân tích tài sản {asset} dựa trên thông tin thị trường sau:
        "{raw_news}"
        
        Nhiệm vụ: Trích xuất xu hướng (Bullish, Bearish, hoặc Neutral), đánh giá độ tự tin (từ 0.0 đến 1.0), 
        và liệt kê ngắn gọn các yếu tố vĩ mô chính định hình thị trường.
        Luôn trả về kết quả dưới định dạng JSON theo đúng cấu trúc được yêu cầu.
        """

        try:
            # Gọi API bằng SDK mới, nhúng Pydantic schema vào config
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=MarketAnalysis,
                    temperature=0.2, # Giữ temperature thấp để AI phân tích logic
                ),
            )
            
            # Parse kết quả json string trả về thành object Pydantic
            parsed_data = MarketAnalysis.model_validate_json(response.text)
            print(f"   => Nhận định AI: {parsed_data.trend} | Độ tự tin: {parsed_data.confidence_score}")
            return parsed_data
            
        except Exception as e:
            print(f"[Analyst Agent] LỖI KHI GỌI API GEMINI: {e}")
            return MarketAnalysis(
                asset=asset, 
                trend="Neutral", 
                confidence_score=0.0, 
                key_drivers=["Lỗi kết nối API Gemini"]
            )
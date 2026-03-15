import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from configs.schemas import MarketAnalysis, DebateResult

# Load biến môi trường từ file .env
load_dotenv()

class DebateRoom:
    # Sử dụng bản Pro để suy luận sâu trong tranh biện, nhưng vẫn tiết kiệm vì chỉ gọi 1 lần
    def __init__(self, model_name="gemini-2.5-flash"):
        self.model_name = model_name
        
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("[LỖI] Không tìm thấy GEMINI_API_KEY trong file .env!")
            
        self.client = genai.Client(api_key=api_key)

    def conduct_debate(self, analysis: MarketAnalysis) -> DebateResult:
        print(f"[Debate Room] Kích hoạt phiên tranh biện nội tại (Token Optimized) bằng {self.model_name}...")
        
        # Prompt ép AI tự suy luận đa chiều nhưng giới hạn token đầu ra cực gắt
        prompt = f"""
        Báo cáo phân tích vĩ mô cho {analysis.asset}:
        - Xu hướng hiện tại: {analysis.trend} (Tự tin: {analysis.confidence_score})
        - Yếu tố dẫn dắt: {', '.join(analysis.key_drivers)}
        
        Yêu cầu nhiệm vụ:
        Hãy thực hiện một cuộc "tranh biện nội tại" cực kỳ ngắn gọn giữa 3 vai trò:
        1. Phe Bò (Bull): Biện luận tìm cơ hội đánh lên (LONG).
        2. Phe Gấu (Bear): Phản biện, vạch lá tìm sâu để đánh xuống (SHORT) hoặc đứng ngoài.
        3. Trọng tài Rủi ro (Judge): Lắng nghe 2 bên và ra quyết định cuối cùng.

        Ràng buộc cốt lõi để tiết kiệm tài nguyên:
        - KHÔNG in quá trình tranh luận. Chỉ trả về kết quả JSON cuối cùng.
        - Quyết định cuối cùng (final_decision) chỉ được phép là: LONG, SHORT, hoặc WAIT.
        - Lý luận đồng thuận (consensus_reasoning) KHÔNG ĐƯỢC VƯỢT QUÁ 40 TỪ. Phải súc tích, đi thẳng vào bản chất và nêu rõ điểm mù rủi ro đã được cân nhắc.
        """

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=DebateResult,
                    temperature=0.3, # Nhiệt độ thấp để trọng tài ra quyết định lạnh lùng, dứt khoát
                ),
            )
            
            parsed_data = DebateResult.model_validate_json(response.text)
            print(f"   => Phán quyết từ Trọng tài: Lệnh {parsed_data.final_decision}")
            print(f"   => Lý do: {parsed_data.consensus_reasoning}")
            
            return parsed_data
            
        except Exception as e:
            print(f"[Debate Room] LỖI KHI GỌI API GEMINI: {e}")
            # Fallback an toàn: Có lỗi là Đứng ngoài bảo toàn vốn
            return DebateResult(
                final_decision="WAIT",
                consensus_reasoning="Lỗi giao tiếp API trong phòng tranh biện. Tự động chuyển trạng thái Đứng ngoài (WAIT)."
            )
# Cấu trúc JSON/Pydantic giao tiếp giữa các Agent
from pydantic import BaseModel, Field
from typing import List, Optional

class MarketAnalysis(BaseModel):
    asset: str = Field(description="Tên tài sản (VD: BTCUSDT)")
    trend: str = Field(description="Xu hướng: Bullish, Bearish, hoặc Neutral")
    confidence_score: float = Field(description="Độ tự tin từ 0.0 đến 1.0")
    key_drivers: List[str] = Field(description="Các yếu tố vĩ mô/tin tức chính")

class DebateResult(BaseModel):
    final_decision: str = Field(description="Quyết định sau tranh biện: LONG, SHORT, hoặc WAIT")
    consensus_reasoning: str = Field(description="Lý luận đồng thuận giải thích quyết định")

class OptimizedParams(BaseModel):
    take_profit_pct: float = Field(description="Tỷ lệ chốt lời (%) tối ưu bằng toán học")
    stop_loss_pct: float = Field(description="Tỷ lệ cắt lỗ (%) tối ưu bằng toán học")
    kelly_position_size: float = Field(description="Khối lượng lệnh (%) theo tiêu chuẩn Kelly")

class RiskAssessment(BaseModel):
    is_approved: bool = Field(description="Chấp thuận (True) hay Phủ quyết (False)")
    adjusted_size: float = Field(description="Khối lượng lệnh sau khi rà soát rủi ro")
    veto_reason: Optional[str] = Field(description="Lý do phủ quyết nếu is_approved = False", default=None)
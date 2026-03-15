# Cảnh sát rủi ro, phủ quyết lệnh
import yaml
from configs.schemas import DebateResult, OptimizedParams, RiskAssessment

class QuantRiskAgent:
    def __init__(self):
        with open("configs/risk_parameters.yaml", "r") as f:
            self.risk_rules = yaml.safe_load(f)["risk_limits"]

    def assess_trade(self, debate: DebateResult, params: OptimizedParams) -> RiskAssessment:
        print(f"[Risk Agent] Rà soát rủi ro cho lệnh {debate.final_decision}...")
        
        if debate.final_decision == "WAIT":
            return RiskAssessment(is_approved=False, adjusted_size=0, veto_reason="Tranh biện chọn Đứng ngoài")

        # Ràng buộc Toán học: Risk/Reward phải đạt chuẩn
        rr_ratio = params.take_profit_pct / params.stop_loss_pct if params.stop_loss_pct > 0 else 0
        if rr_ratio < self.risk_rules["min_risk_reward_ratio"]:
            return RiskAssessment(
                is_approved=False, 
                adjusted_size=0, 
                veto_reason=f"Risk/Reward {rr_ratio:.2f} quá thấp (< {self.risk_rules['min_risk_reward_ratio']})"
            )

        # Ràng buộc Vốn: Không vượt quá quy định
        safe_size = min(params.kelly_position_size, self.risk_rules["max_position_size_pct"])
        
        print(f"[Risk Agent] ĐÃ DUYỆT! Khối lượng điều chỉnh: {safe_size}% vốn.")
        return RiskAssessment(is_approved=True, adjusted_size=safe_size)
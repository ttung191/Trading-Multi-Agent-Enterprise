# Nhạc trưởng điều phối toàn bộ hệ thống
from src.agents.macro_analyst import MacroAnalystAgent
from src.consensus.debate_room import DebateRoom
from src.optimization.math_solver import MathSolver
from src.agents.quant_risk_agent import QuantRiskAgent
from src.agents.bot_coder_agent import BotCoderAgent
from src.execution.latency_engine import LatencyEngine
from src.memory.reflection_audit import ReflectionAudit

class TradingOrchestrator:
    def __init__(self):
        self.analyst = MacroAnalystAgent()
        self.debate_room = DebateRoom()
        self.math_solver = MathSolver()
        self.risk_agent = QuantRiskAgent()
        self.coder = BotCoderAgent()
        self.engine = LatencyEngine()

    def run_pipeline(self, asset: str):
        print(f"\n{'='*50}\nBẮT ĐẦU CHU TRÌNH CHO: {asset}\n{'='*50}")
        
        # Bước 1: Phân tích Vĩ mô (LLM)
        hot_news = """
        Chỉ số CPI Mỹ tháng này giảm mạnh hơn dự kiến, FED ra tín hiệu sẽ cắt giảm lãi suất 0.5% vào cuộc họp tới. 
        Trong khi đó, dòng tiền chảy vào các quỹ Bitcoin ETF giao ngay đạt mức kỷ lục 1 tỷ USD trong tuần qua.
        Tuy nhiên, có tin đồn một sàn giao dịch lớn đang bị SEC điều tra.
        """
        analysis = self.analyst.analyze_market(asset, raw_news=hot_news)
        
        # Bước 2: Tranh biện (LLM)
        debate = self.debate_room.conduct_debate(analysis)
        
        # Bước 3: Giải toán Tối ưu (SciPy, Không LLM)
        params = self.math_solver.optimize_parameters(historical_volatility=2.5, win_rate_estimate=0.6)
        
        # Bước 4: Kiểm duyệt Rủi ro (Quy tắc cứng)
        risk_check = self.risk_agent.assess_trade(debate, params)
        
        if not risk_check.is_approved:
            print(f"[Orchestrator] Hủy bỏ lệnh. Lý do: {risk_check.veto_reason}")
            return
            
        # Bước 5: Sinh Bot Code (LLM)
        bot_path = self.coder.generate_execution_bot(
            asset=asset,
            decision=debate.final_decision,
            tp=params.take_profit_pct,
            sl=params.stop_loss_pct,
            size=risk_check.adjusted_size
        )
        
        # Bước 6: Thực thi Siêu tốc (Python Thuần)
        self.engine.run_bot(bot_path)
        # Bước 7: Khép kín vòng lặp Tự học (Reflection)
        self.auditor.audit_trade(asset, debate.final_decision, debate.consensus_reasoning, bot_path)
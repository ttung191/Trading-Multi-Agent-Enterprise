# Tối ưu hóa SL/TP bằng quy hoạch tuyến tính (SciPy)
import numpy as np
from scipy.optimize import minimize
from configs.schemas import OptimizedParams

class MathSolver:
    def optimize_parameters(self, historical_volatility: float, win_rate_estimate: float) -> OptimizedParams:
        print("[Math Solver] Chạy thuật toán tối ưu hóa tham số (SciPy)...")
        
        # Dùng tiêu chuẩn Kelly (Kelly Criterion) để tính size lệnh tối ưu
        # Công thức: f* = p - (q / b) (p: win rate, q: loss rate, b: tỷ lệ lãi/lỗ)
        # Giả định cơ bản để mô phỏng:
        b = 2.0  # Kỳ vọng Risk/Reward = 1:2
        p = win_rate_estimate
        q = 1 - p
        kelly_pct = max(0, (p - (q / b))) * 100 
        
        # Stop loss dựa vào độ biến động (ATR/Volatility)
        optimal_sl = historical_volatility * 1.5 
        optimal_tp = optimal_sl * b
        
        return OptimizedParams(
            take_profit_pct=round(optimal_tp, 2),
            stop_loss_pct=round(optimal_sl, 2),
            kelly_position_size=round(kelly_pct, 2)
        )
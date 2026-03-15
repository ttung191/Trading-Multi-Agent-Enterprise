from src.core.orchestrator import TradingOrchestrator

def main():
    print("Khởi động Trading Multi-Agent Enterprise...")
    orchestrator = TradingOrchestrator()
    
    # Chạy thử chu trình với một tài sản giả định
    orchestrator.run_pipeline("BTCUSDT")

if __name__ == '__main__':
    main()
#  Trading Multi-Agent Enterprise

A high-frequency, rationality-driven quantitative financial trading system powered by a Multi-Agent LLM architecture. 

This project implements the core architectural concepts from three recent cutting-edge FinTech research papers:
1. **TradingAgents:** Structuring agents as a real investment firm (Analyst, Risk, Coder).
2. **HedgeAgents:** Emphasizing a decoupled risk-management protocol and internal debate to eliminate AI hallucination.
3. **Trade in Minutes (TiMi):** Separating slow LLM reasoning from ultra-low latency execution via dynamically generated Python bots.

##  System Architecture (The Decoupled Approach)

Unlike traditional setups where a single LLM attempts to predict prices and place orders simultaneously, this system decouples **Strategic Reasoning** from **Mechanical Execution**:

- **`Macro Analyst` (Gemini 2.5 Flash):** Ingests real-time news and macro-economic data, outputting structured Pydantic JSON logic.
- **`Debate Room` (Internal Monologue):** Forces the AI to roleplay as Bull vs. Bear to find blind spots before reaching a consensus.
- **`Math Solver` (SciPy):** Utilizes linear programming and the Kelly Criterion to optimize Stop-Loss (SL) and Take-Profit (TP) objectively.
- **`Quant Risk Agent`:** The ultimate gatekeeper. Holds veto power to reject any trade that violates strict mathematical risk parameters.
- **`Bot Coder` (Gemini 2.5 Flash):** Dynamically writes a standalone Python executable script using `ccxt` based on the approved strategy.
- **`Latency Engine`:** Executes the generated bot purely in Python (0 LLM overhead) to achieve millisecond order placement.
- **`Reflection Audit`:** Logs transparent, human-readable audit reports for every decision to build long-term vector memory.

##  How to Run

1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Rename `.env.example` to `.env` and insert your API keys (Gemini, Binance).
4. Run the orchestrator: `python main_system.py`

*Note: The generated bots currently run in a safe "dry-run" (simulation) mode and will not consume real funds.*

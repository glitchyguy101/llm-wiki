# TradingAgents

*Created: 2026-04-28 | Tags: LLM, trading, agents, finance, AI*

## Summary

TradingAgents is a novel stock trading framework that simulates the collaborative dynamics of real-world trading firms by employing multiple Large Language Model (LLM)-powered agents with specialized roles. It contrasts with single-agent systems by replicating organizational workflows for more robust and explainable trading strategies.

## System Architecture and Agent Roles

The framework is organized into several teams, each with distinct agent roles:

1.  **Analyst Team:**
    *   **Fundamental Analyst Agents:** Evaluate company financials, earnings reports, and intrinsic value.
    *   **Sentiment Analyst Agents:** Gauge market sentiment from social media and sentiment scores.
    *   **News Analyst Agents:** Analyze news articles and macroeconomic indicators.
    *   **Technical Analyst Agents:** Analyze price patterns and trading volumes using technical indicators.

2.  **Researcher Team:**
    *   **Bullish Researchers:** Advocate for investment opportunities by highlighting positive indicators.
    *   **Bearish Researchers:** Focus on potential downsides, risks, and negative market signals.
    *   These agents engage in debates to reach a balanced understanding.

3.  **Trader Agents:**
    *   Evaluate insights from analysts and researchers.
    *   Decide on trade timing and size.
    *   Place buy or sell orders and adjust portfolio allocations.

4.  **Risk Management Team:**
    *   Monitor and control exposure to market risks.
    *   Implement risk mitigation strategies.
    *   Provide feedback to traders on risk exposures.

5.  **Fund Manager:**
    *   Reviews decisions and risk assessments.
    *   Approves and executes trades.

## Communication Protocol

*   **Structured Communication:** Agents process information and return completed reports, querying details from a global state. This reduces message corruption and improves efficiency.
*   **Hybrid Approach:** Combines structured outputs for control with natural language dialogue for debates and collaboration.
*   **Agent Interactions:** Primarily through structured documents (reports), with natural language used for focused debates.

## Backbone LLMs

*   **Task-Specific LLM Selection:** Strategic selection of LLMs based on task complexity and speed.
    *   **Quick-thinking models** (e.g., gpt-4o-mini, gpt-4o) for fast, low-depth tasks.
    *   **Deep-thinking models** (e.g., o1-preview) for reasoning-intensive tasks.
*   **Deployment:** Allows deployment without GPUs and ensures seamless model exchangeability.

## Key Features and Advantages

*   **Realistic Organizational Modeling:** Simulates real-world trading firm structures and collaboration.
*   **Enhanced Communication:** Structured protocol and focused debates improve clarity and reduce information loss.
*   **Improved Performance:** Demonstrates superior cumulative returns, Sharpe ratio, and reduced maximum drawdown compared to baselines.
*   **Explainability:** Decisions are communicated in natural language with detailed reasoning, offering transparency.

## References / Code

*   [[TradingAgents.txt]] (Raw source file)

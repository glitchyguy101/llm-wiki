# Prompt Engineering Best Practices
*Created: 07-30-2024 | Tags: AI, LLM, Prompt Engineering, Best Practices*

## Summary
This guide outlines best practices for prompt engineering to effectively interact with Large Language Models (LLMs). It covers techniques to improve the quality, relevance, and accuracy of LLM outputs.

## Details
Prompt engineering is the process of structuring prompts to elicit desired responses from LLMs. Key best practices include:

### 1. Be Clear and Specific
*   **Provide clear and concise instructions:** Avoid ambiguity. State exactly what you want the LLM to do.
*   **Use delimiters:** Clearly separate different parts of the prompt (e.g., using triple quotes, XML tags, or markdown).
*   **Specify the desired output format:** If you need JSON, a list, or a specific structure, explicitly ask for it.

### 2. Give Examples (Few-Shot Prompting)
*   **Provide examples of desired input/output pairs:** This helps the LLM understand the task and the expected format, especially for complex tasks.

### 3. Break Down Complex Tasks
*   **Decompose complex tasks into smaller, manageable steps:** Guide the LLM through a multi-step process rather than asking it to do everything at once.

### 4. Assign a Role
*   **Assign a persona or role to the LLM:** Instruct the LLM to act as an expert in a specific field (e.g., "You are a marketing specialist," "Act as a Python programmer"). This can influence the tone and content of the response.

### 5. Use Iterative Refinement
*   **Start with a simple prompt and iterate:** Refine your prompt based on the LLM's responses. If the output isn't satisfactory, adjust the prompt by adding more context, constraints, or examples.

### 6. Specify Constraints and Negative Constraints
*   **Define what the LLM should avoid:** Explicitly state what not to include in the response.
*   **Set length limits:** Ask for responses within a certain word or sentence count.

### 7. Think Step-by-Step (Chain-of-Thought Prompting)
*   **Encourage the LLM to think step-by-step:** Adding phrases like "Let's think step by step" can lead to more logical and accurate reasoning, especially for complex problems.

## References / Code
*   [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
*   [DeepLearning.AI Prompt Engineering for Developers Course](https://www.deeplearning.ai/courses/chatgpt-prompt-engineering-for-developers/)

[[Backlinks]]
*   [[index.md]]
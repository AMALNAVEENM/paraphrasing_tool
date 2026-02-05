# AI-Powered Paraphrasing Tool

Generates fluent, grammatically correct paraphrases using T5 transformer.

## Features
- T5-small model for efficient paraphrasing
- Grammar & spelling correction (LanguageTool)
- Sentence-wise processing for long texts
- Evaluation metrics (ROUGE, BERTScore, semantic similarity)

## Requirements
- Python 3.8+
- Java 8+ (for LanguageTool)
- GPU optional (runs on CPU)

## Installation
```bash
pip install -r requirements.txt
Evaluation Report (Example)
Metric
Score
Interpretation
ROUGE-L
0.78
High lexical overlap
BERTScore F1
0.92
Strong semantic similarity
Semantic Similarity
0.89
Preserves meaning effectively
Sample Output
Input: "The weather is very nice today..."
Output: "The weather is lovely today..."

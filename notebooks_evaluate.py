{
  "metadata": {
    "kernelspec": {
      "name": "xpython",
      "display_name": "Python 3.13 (XPython)",
      "language": "python"
    },
    "language_info": {
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "version": "3.13.1"
    }
  },
  "nbformat_minor": 5,
  "nbformat": 4,
  "cells": [
    {
      "id": "adf66b27-902b-427c-8061-62154b009d81",
      "cell_type": "code",
      "source": "\"\"\"\nEvaluation Module for Paraphrasing Tool\n- Computes ROUGE, BERTScore, semantic similarity\n\"\"\"\n\nfrom rouge_score import rouge_scorer\nfrom bert_score import score as bert_score\nfrom sentence_transformers import SentenceTransformer\nimport numpy as np\n\ndef evaluate_paraphrase(original, paraphrased):\n    \"\"\"Evaluate paraphrase quality.\"\"\"\n    results = {}\n    \n    # ROUGE\n    scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)\n    rouge = scorer.score(original, paraphrased)\n    results['ROUGE-L'] = rouge['rougeL'].fmeasure\n    \n    # BERTScore\n    P, R, F1 = bert_score([paraphrased], [original], lang=\"en\", verbose=False)\n    results['BERTScore F1'] = F1.item()\n    \n    # Semantic Similarity (Sentence-BERT)\n    model = SentenceTransformer('all-MiniLM-L6-v2')\n    embeddings = model.encode([original, paraphrased])\n    similarity = np.dot(embeddings[0], embeddings[1]) / (\n        np.linalg.norm(embeddings[0]) * np.linalg.norm(embeddings[1])\n    )\n    results['Semantic Similarity'] = similarity\n    \n    return results\n\n# Example usage\nif __name__ == \"__main__\":\n    original = \"The quick brown fox jumps over the lazy dog.\"\n    paraphrased = \"A fast brown fox leaps over a sleepy dog.\"\n    \n    scores = evaluate_paraphrase(original, paraphrased)\n    print(\"Evaluation Results:\")\n    for metric, value in scores.items():\n        print(f\"{metric}: {value:.4f}\")",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": null
    }
  ]
}
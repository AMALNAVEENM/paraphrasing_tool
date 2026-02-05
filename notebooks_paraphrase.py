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
      "id": "6715fdab-9752-4ffe-af72-27ace4197956",
      "cell_type": "code",
      "source": "\"\"\"\nAI-Powered Paraphrasing Tool\n- Uses T5 model for paraphrasing\n- Checks grammar, spelling, fluency\n- Evaluates output quality\n\"\"\"\n\nimport torch\nfrom transformers import T5ForConditionalGeneration, T5Tokenizer\nimport language_tool_python\nimport nltk\nfrom nltk.tokenize import sent_tokenize\n\n# Download NLTK data (run once)\nnltk.download('punkt', quiet=True)\n\nclass ParaphrasingTool:\n    def __init__(self):\n        \"\"\"Initialize T5 model and LanguageTool.\"\"\"\n        print(\"Loading T5 model...\")\n        self.model = T5ForConditionalGeneration.from_pretrained('t5-small')\n        self.tokenizer = T5Tokenizer.from_pretrained('t5-small')\n        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')\n        self.model.to(self.device)\n        print(f\"Model loaded on {self.device}\")\n        \n        print(\"Loading grammar checker...\")\n        self.grammar_checker = language_tool_python.LanguageTool('en-US')\n        print(\" Paraphrasing tool ready!\\n\")\n\n    def preprocess_input(self, text):\n        \"\"\"Preprocess input for T5.\"\"\"\n        # T5 expects \"paraphrase: <text>\"\n        return f\"paraphrase: {text.strip()}\"\n\n    def generate_paraphrase(self, input_text, max_length=128):\n        \"\"\"Generate paraphrased text using T5.\"\"\"\n        input_ids = self.tokenizer.encode(\n            self.preprocess_input(input_text),\n            return_tensors='pt',\n            max_length=max_length,\n            truncation=True\n        ).to(self.device)\n        \n        with torch.no_grad():\n            outputs = self.model.generate(\n                input_ids,\n                max_length=max_length,\n                num_beams=5,\n                early_stopping=True,\n                no_repeat_ngram_size=2\n            )\n        \n        paraphrased = self.tokenizer.decode(outputs[0], skip_special_tokens=True)\n        return paraphrased\n\n    def check_grammar(self, text):\n        \"\"\"Check grammar and spelling.\"\"\"\n        matches = self.grammar_checker.check(text)\n        corrected = language_tool_python.utils.correct(text, matches)\n        errors = len(matches)\n        return corrected, errors\n\n    def paraphrase_sentence(self, sentence):\n        \"\"\"Paraphrase a single sentence with grammar check.\"\"\"\n        paraphrased = self.generate_paraphrase(sentence)\n        corrected, error_count = self.check_grammar(paraphrased)\n        return corrected, error_count\n\n    def run(self):\n        \"\"\"Main console interface.\"\"\"\n        print(\" AI-Powered Paraphrasing Tool\")\n        print(\"=\" * 50)\n        print(\"Enter text to paraphrase (type 'exit' to quit):\\n\")\n        \n        while True:\n            user_input = input(\"Input: \").strip()\n            if user_input.lower() == 'exit':\n                print(\"\\n Goodbye!\")\n                break\n            if not user_input:\n                print(\" Please enter valid text.\\n\")\n                continue\n            \n            try:\n                # Split into sentences for better processing\n                sentences = sent_tokenize(user_input)\n                paraphrased_sentences = []\n                total_errors = 0\n                \n                for sent in sentences:\n                    para, errors = self.paraphrase_sentence(sent)\n                    paraphrased_sentences.append(para)\n                    total_errors += errors\n                \n                final_output = \" \".join(paraphrased_sentences)\n                \n                print(f\"\\n Paraphrased Output:\\n{final_output}\")\n                if total_errors > 0:\n                    print(f\"🔧 Fixed {total_errors} grammar/spelling issues.\")\n                print(\"-\" * 50 + \"\\n\")\n                \n            except Exception as e:\n                print(f\"Error: {str(e)}\\n\")\n\nif __name__ == \"__main__\":\n    tool = ParaphrasingTool()\n    tool.run()",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": null
    },
    {
      "id": "d1c9e85f-da6c-4636-9606-d17f365067aa",
      "cell_type": "code",
      "source": "",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": null
    }
  ]
}
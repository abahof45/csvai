import pandas as pd
import numpy as np
import pickle
import os

class MemoryAI:
    def __init__(self, memory_file="knowledge.pkl"):
        self.memory_file = memory_file
        self.knowledge = {}  # {question: answer}
        self._load_memory()

    def _load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "rb") as f:
                self.knowledge = pickle.load(f)

    def _save_memory(self):
        with open(self.memory_file, "wb") as f:
            pickle.dump(self.knowledge, f)

    def learn(self, question, answer):
        """Learn a single Q&A"""
        self.knowledge[question.lower()] = answer
        self._save_memory()

    def ask(self, question):
        """Answer if known, else return None"""
        q = question.lower()
        if q in self.knowledge:
            return self.knowledge[q]
        return None

    def bulk_learn_csv(self, filepath):
        """
        Learn from CSV file with columns: question, answer
        """
        df = pd.read_csv(filepath)

        if "question" not in df.columns or "answer" not in df.columns:
            raise ValueError("CSV must contain 'question' and 'answer' columns")

        for _, row in df.iterrows():
            self.learn(str(row["question"]), str(row["answer"]))

        print(f"✅ Learned {len(df)} Q&A pairs from {filepath}")
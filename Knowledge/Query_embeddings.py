import os
import json
import torch
import ollama
from sentence_transformers import util

MODEL_NAME = "embeddinggemma"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings_gemma")

def start_querying():
    if not os.path.exists(DATABASE_FILE): return
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        database = json.load(f)
    db_embeddings = torch.tensor([item["embedding"] for item in database], dtype=torch.float32)

    while True:
        question = input("\nQuery (q to quit): ")
        if question.lower() == 'q': break
        try:
            hits = util.cos_sim(torch.tensor(ollama.embeddings(model=MODEL_NAME, prompt=question)["embedding"], dtype=torch.float32), db_embeddings)[0]
            top = torch.topk(hits, k=3)
            for score, idx in zip(top[0], top[1]):
                match = database[idx.item()]
                print(f"\n[{score:.2f}] {match['source']}\n{match['text'][:200]}...")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    start_querying()

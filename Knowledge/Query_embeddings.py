"""
Liquid Galaxy Wiki - Query Embeddings
Model: all-MiniLM-L6-v2

This script finds the most similar snippets in the wiki for your question.
"""

import os
import json
import torch
from sentence_transformers import SentenceTransformer, util

# CONFIGURATION
MODEL_NAME = "all-MiniLM-L6-v2"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings.json")

def start_querying():
    if not os.path.exists(DATABASE_FILE):
        print("❌ Error: 'wiki_embeddings.json' not found. Run 'python create_embeddings.py' first!")
        return

    print("📂 Loading knowledge and model...")
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        database = json.load(f)

    model = SentenceTransformer(MODEL_NAME)
    db_embeddings = torch.tensor([item["embedding"] for item in database], dtype=torch.float32)

    print("\n💡 Knowledge Base Ready!")
    
    while True:
        question = input("\nAsk something about Liquid Galaxy (or 'q' to quit): ")
        if question.lower() == 'q':
            break
            
        question_vector = model.encode(question, convert_to_tensor=True)
        hits = util.cos_sim(question_vector, db_embeddings)[0]
        top_results = torch.topk(hits, k=3)

        print("\n" + "="*60)
        print(f"RESULTS FOR: {question}")
        print("="*60)

        for score, idx in zip(top_results[0], top_results[1]):
            match = database[idx.item()]
            print(f"\n[Confidence: {score:.2f}] | Source: {match['source']}")
            print(f"Content: {match['text'][:250]}...")
            print("-" * 40)

if __name__ == "__main__":
    start_querying()

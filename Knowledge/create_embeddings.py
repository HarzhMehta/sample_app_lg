"""
Liquid Galaxy Wiki - Create Embeddings
Model: all-MiniLM-L6-v2 (Non-gated, very fast)

This script:
1. Loads parsed wiki files from 'LG_wiki_parsed'
2. Splits them into chunks
3. Uses the MiniLM model to turn text into embeddings
4. Saves everything to 'wiki_embeddings.json'
"""

import os
import json
from tqdm import tqdm
from sentence_transformers import SentenceTransformer

# CONFIGURATION
MODEL_NAME = "all-MiniLM-L6-v2"
INPUT_DIR = os.path.join(os.path.dirname(__file__), "LG_wiki_parsed")
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings.json")

def chunk_text(text, size=800, overlap=100):
    """Simple function to split text into chunks"""
    chunks = []
    for i in range(0, len(text), size - overlap):
        chunks.append(text[i : i + size])
    return chunks

def run_creation():
    print(f"🚀 Loading model: {MODEL_NAME}")
    model = SentenceTransformer(MODEL_NAME)
    
    print(f"📂 Reading files from {INPUT_DIR}...")
    data_to_save = []
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".md")]
    
    for filename in tqdm(files, desc="Processing Files"):
        with open(os.path.join(INPUT_DIR, filename), "r", encoding="utf-8") as f:
            content = f.read()
            
        chunks = chunk_text(content)
        for chunk_text_part in chunks:
            data_to_save.append({
                "source": filename,
                "text": chunk_text_part
            })

    print(f"🧠 Encoding {len(data_to_save)} chunks... Please wait.")
    texts = [item["text"] for item in data_to_save]
    embeddings = model.encode(texts, show_progress_bar=True)

    # Add embeddings to our data list
    for i, item in enumerate(data_to_save):
        item["embedding"] = embeddings[i].tolist()

    print(f"💾 Saving embeddings to {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, indent=2)

    print("\n✅ Success! Now you can run 'python Query_embeddings.py'")

if __name__ == "__main__":
    run_creation()

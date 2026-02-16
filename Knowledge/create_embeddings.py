import os
import json
from tqdm import tqdm
import ollama

MODEL_NAME = "embeddinggemma"
INPUT_DIR = os.path.join(os.path.dirname(__file__), "LG_wiki_parsed")
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), "wiki_embeddings_gemma")

def chunk_text(text, size=800, overlap=100):
    return [text[i : i + size] for i in range(0, len(text), size - overlap)]

def run_creation():
    if not os.path.exists(INPUT_DIR): return
    
    data_to_save = []
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".md")]
    
    for filename in files:
        with open(os.path.join(INPUT_DIR, filename), "r", encoding="utf-8") as f:
            for chunk in chunk_text(f.read()):
                data_to_save.append({"source": filename, "text": chunk})

    print(f"Generating embeddings for {len(data_to_save)} chunks...")
    for item in tqdm(data_to_save):
        try:
            item["embedding"] = ollama.embeddings(model=MODEL_NAME, prompt=item["text"])["embedding"]
        except Exception:
            item["embedding"] = None

    data_to_save = [i for i in data_to_save if i["embedding"]]
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, indent=2)
    print("Success!")

if __name__ == "__main__":
    run_creation()

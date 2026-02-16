import os
import json
import torch
import ollama
from sentence_transformers import util

EMBED_MODEL = "embeddinggemma"
CHAT_MODEL = "gemma2:2b"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "..", "wiki_embeddings_gemma")

SYSTEM_PROMPT = """
You are 'Buddy', a Liquid Galaxy expert and educational mentor. 
1. Help users understand Liquid Galaxy through the provided wiki context.
2. Brainstorm creative ideas for LG projects.
3. Provide direct answers and explain the logic.
4. Suggestions to read the docs if context is missing.
"""

class BuddyAgent:
    def __init__(self):
        self.chat_history = []
        self.database = self._load_database()
        self.db_embeddings = torch.tensor([item["embedding"] for item in self.database], dtype=torch.float32) if self.database else None

    def _load_database(self):
        if not os.path.exists(DATABASE_FILE):
            return None
        with open(DATABASE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    def retrieve_context(self, query, top_k=5):
        if not self.database: return ""
        try:
            response = ollama.embeddings(model=EMBED_MODEL, prompt=query)
            query_vector = torch.tensor(response["embedding"], dtype=torch.float32)
            hits = util.cos_sim(query_vector, self.db_embeddings)[0]
            top_results = torch.topk(hits, k=min(top_k, len(self.database)))

            context = "\n--- Wiki Context ---\n"
            for idx in top_results[1]:
                match = self.database[idx.item()]
                context += f"Source: {match['source']}\nContent: {match['text']}\n\n"
            return context
        except Exception:
            return ""

    def chat(self, user_input):
        context = self.retrieve_context(user_input)
        messages = [{"role": "system", "content": f"{SYSTEM_PROMPT}\n\nContext:\n{context}"}]
        messages.extend(self.chat_history[-4:])
        messages.append({"role": "user", "content": user_input})

        try:
            stream = ollama.chat(model=CHAT_MODEL, messages=messages, stream=True)
            print("\n✨ Buddy: ", end="", flush=True)
            full_reply = ""
            for chunk in stream:
                content = chunk['message']['content']
                print(content, end="", flush=True)
                full_reply += content
            print("\n")
            self.chat_history.append({"role": "user", "content": user_input})
            self.chat_history.append({"role": "assistant", "content": full_reply})
        except Exception as e:
            print(f"Buddy Error: {e}")

if __name__ == "__main__":
    agent = BuddyAgent()
    print("Buddy Active. Type 'exit' to quit.")
    while True:
        user_input = input("👤 You: ").strip()
        if user_input.lower() in ['quit', 'exit']: break
        if user_input: agent.chat(user_input)

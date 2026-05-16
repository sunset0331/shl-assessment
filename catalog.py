import json
from rank_bm25 import BM25Okapi
import re

class CatalogManager:
    def __init__(self, catalog_path="catalog.json"):
        with open(catalog_path, "r", encoding="utf-8") as f:
            self.catalog = json.load(f)
            
        # Prepare docs for BM25
        self.corpus = []
        for item in self.catalog:
            # Combine relevant fields for text search
            text = f"{item.get('name', '')} {item.get('description', '')} {item.get('job_levels_raw', '')} " \
                   f"{' '.join(item.get('keys', []))}"
            # Tokenize
            tokens = self._tokenize(text)
            self.corpus.append(tokens)
            
        self.bm25 = BM25Okapi(self.corpus)

    def _tokenize(self, text):
        # simple alphanumeric tokenization
        text = text.lower()
        return re.findall(r'\w+', text)

    def search(self, query: str, top_k: int = 10):
        if not query.strip():
            return []
        
        tokenized_query = self._tokenize(query)
        # Get scores
        doc_scores = self.bm25.get_scores(tokenized_query)
        
        # Get top k
        top_n_indices = sorted(range(len(doc_scores)), key=lambda i: doc_scores[i], reverse=True)[:top_k]
        
        results = []
        for idx in top_n_indices:
            # Only include if score > 0
            if doc_scores[idx] > 0:
                item = self.catalog[idx]
                results.append({
                    "name": item.get("name"),
                    "url": item.get("link"),
                    "test_type": item.get("keys", [""])[0] if item.get("keys") else ""
                })
                
        return results

# Global singleton
catalog_manager = None
try:
    catalog_manager = CatalogManager()
except FileNotFoundError:
    print("WARNING: catalog.json not found. Please place catalog.json in the root directory.")

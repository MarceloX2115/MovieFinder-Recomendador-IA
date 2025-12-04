import pandas as pd
from supabase import create_client
from google import genai  # SDK Gemini

# configurar chaves
SUPABASE_URL = "https://eydwdeepxhgzhmdoykwm.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImV5ZHdkZWVweGhnemhtZG95a3dtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjQ3MjQ5NjYsImV4cCI6MjA4MDMwMDk2Nn0.bzV7y4ABtNW-J8Z85nCfrCKjQO6-S60yf5RUvUCQ3MI"
GEMINI_API_KEY = "AIzaSyAr2lvqvlEpTYmq2TGE4LLM3FU2PI-Q_H0"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
client = genai.Client(api_key=GEMINI_API_KEY)

TABELA = "movies"
MODEL = "gemini-embedding-001"  # ou outro disponível

df = pd.read_csv("movies.csv")
print(f"Carregados {len(df)} filmes")

for _, row in df.iterrows():
    texto = f"{row['title']} {row.get('genre', '')} {row.get('synopsis', '')}"
    resp = client.models.embed_content(model=MODEL, contents=texto)
    embedding = resp.embeddings[0].values

    supabase.table(TABELA).insert({
        "id": int(row["id"]),
        "title": row["title"],
        "genre": row.get("genre",""),
        "synopsis": row.get("synopsis",""),
        "embedding": embedding
    }).execute()

    print("Inserido", row["title"])

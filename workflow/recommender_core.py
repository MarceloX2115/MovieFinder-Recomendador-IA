import pandas as pd
from supabase import create_client
from google import genai
import numpy as np

SUPABASE_URL = "https://eydwdeepxhgzhmdoykwm.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImV5ZHdkZWVweGhnemhtZG95a3dtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjQ3MjQ5NjYsImV4cCI6MjA4MDMwMDk2Nn0.bzV7y4ABtNW-J8Z85nCfrCKjQO6-S60yf5RUvUCQ3MI"
GEMINI_API_KEY = "AIzaSyAr2lvqvlEpTYmq2TGE4LLM3FU2PI-Q_H0"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL = "gemini-embedding-001"  # mesmo modelo do ingest



def gerar_embedding(texto):
    response = client.models.embed_content(
        model=MODEL,
        contents=[texto] 
    )
    return response.embeddings[0].values 


 

# Função de recomendação 

def recomendar_filmes(texto_usuario, k=5):
    print("\nGerando embedding do usuário...")
    emb_user = gerar_embedding(texto_usuario)

    print("Buscando filmes similares no Supabase...")

    response = supabase.rpc(
        "match_movies",  # função SQL
        {
            # 'query_embedding' recebe a lista de floats
            "query_embedding": emb_user, 
            "match_count": k
        }
    ).execute()

    return response.data

import os

import psycopg
from sentence_transformers import SentenceTransformer
# Step 1: Connect to PostgreSQL

conn = psycopg.connect(
    host="127.0.0.1",
    port=5433,
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
)

print("Database connection established.")
# Step 2: Read one chunk from PostgreSQL

row = conn.execute(
    "SELECT id, content FROM chunks ORDER BY id LIMIT 1"
).fetchone()

chunk_id = row[0]
chunk_text = row[1]

print("Chunk ID:", chunk_id)
print("Chunk content:", chunk_text)

# Step 3: Load the embedding model

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

print("Embedding model loaded.")

# Step 4: Create an embedding

vector = model.encode(chunk_text)

print("Embedding created.")
print("Vector shape:", vector.shape)
print("First 5 numbers:", vector[:5])

conn.close()

# Step 5: Open database connection again

conn = psycopg.connect(
    host="127.0.0.1",
    port=5433,
    dbname=os.environ["POSTGRES_DB"],
    user=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
)

print("Database connection reopened.")

# Step 6: Save the embedding in PostgreSQL

conn.execute(
    """
    INSERT INTO embeddings (chunk_id, embedding, model_name)
    VALUES (%s, %s::vector, %s)
    ON CONFLICT (chunk_id) DO UPDATE
    SET embedding = EXCLUDED.embedding,
        model_name = EXCLUDED.model_name
    """,
    (
        chunk_id,
        str(vector.tolist()),
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )
)

conn.commit()

print("Embedding saved successfully.")
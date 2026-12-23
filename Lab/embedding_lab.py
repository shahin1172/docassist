from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# Sentences stored in our document
sentences = [
    "Artificial Intelligence is a field of computer science.",
    "AI is a branch of computer science.",
    "I like eating pizza.",
    "Machine Learning is a part of Artificial Intelligence.",
    "Python is a programming language."
]

# User's question
query = "What is AI?"

# Convert document sentences into vectors
document_embeddings = model.encode(sentences)

# Convert user's question into a vector
query_embedding = model.encode(query)

# Compare the question with all document sentences
similarities = util.cos_sim(
    query_embedding,
    document_embeddings
)

print("User question:", query)
print("\nSearch results:")

results = []

for i, score in enumerate(similarities[0]):
    results.append({
        "sentence": sentences[i],
        "score": score.item()
    })

results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)

print("Ranked Search Results:")

for rank, result in enumerate(results, start=1):
    print(f"Rank: {rank}")
    print(f"Sentence: {result['sentence']}")
    print(f"Similarity: {result['score']:.4f}")
    print()

from pathlib import Path
import re
import tiktoken


# ==========================================
# 1. Read the document
# ==========================================

file_path = Path("sample_document.txt")
text = file_path.read_text(encoding="utf-8")

encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode(text)

print("=" * 50)
print("DOCUMENT INFORMATION")
print("=" * 50)

print("Total characters:", len(text))
print("Total tokens:", len(tokens))


# ==========================================
# 2. Fixed-size chunking
# ==========================================

chunk_size = 30

chunks = []

for i in range(0, len(tokens), chunk_size):
    chunk = tokens[i:i + chunk_size]
    chunks.append(chunk)

print("\n" + "=" * 50)
print("FIXED-SIZE CHUNKING")
print("=" * 50)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(encoding.decode(chunk))
    print("Token count:", len(chunk))


# ==========================================
# 3. Fixed-size chunking with overlap
# ==========================================

chunk_size = 30
chunk_overlap = 5
step = chunk_size - chunk_overlap

chunks = []

for i in range(0, len(tokens), step):
    chunk = tokens[i:i + chunk_size]

    if chunk:
        chunks.append(chunk)

print("\n" + "=" * 50)
print("FIXED-SIZE CHUNKING WITH OVERLAP")
print("=" * 50)

print("Chunk size:", chunk_size)
print("Chunk overlap:", chunk_overlap)
print("Step:", step)
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(encoding.decode(chunk))
    print("Token count:", len(chunk))

total_chunk_tokens = sum(len(chunk) for chunk in chunks)
extra_tokens = total_chunk_tokens - len(tokens)

overlap_percentage = (
    extra_tokens / len(tokens)
) * 100 if tokens else 0

print("\nOriginal token count:", len(tokens))
print("Total chunk tokens:", total_chunk_tokens)
print("Extra tokens:", extra_tokens)
print(f"Extra token percentage: {overlap_percentage:.2f}%")


# ==========================================
# 4. Sentence-aware chunking
# ==========================================

# ==========================================
# 4. Sentence-aware chunking with overlap
# ==========================================

chunk_size = 30

paragraphs = text.split("\n\n")
sentences = []

for paragraph in paragraphs:
    paragraph = paragraph.strip()

    if not paragraph:
        continue

    paragraph_sentences = re.split(
        r'(?<=[.!?])\s+',
        paragraph
    )

    for sentence in paragraph_sentences:
        if sentence.strip():
            sentences.append(sentence.strip())


chunks = []
current_chunk = []
last_sentence_tokens = []

for sentence in sentences:

    sentence_tokens = encoding.encode(sentence)

    # Handle a sentence larger than chunk_size
    if len(sentence_tokens) > chunk_size:

        if current_chunk:
            chunks.append(current_chunk)
            current_chunk = []

        for i in range(0, len(sentence_tokens), chunk_size):
            chunks.append(
                sentence_tokens[i:i + chunk_size]
            )

        last_sentence_tokens = []
        continue

    separator_tokens = (
        encoding.encode(" ") if current_chunk else []
    )

    current_size = len(current_chunk)

    # Check whether the next sentence fits
    if current_size + len(separator_tokens) + len(sentence_tokens) > chunk_size:

        # Save the current chunk
        chunks.append(current_chunk)

        # Try to carry the last complete sentence forward
        separator_tokens = encoding.encode(" ")

        new_chunk = (
            last_sentence_tokens
            + separator_tokens
            + sentence_tokens
        )

        # Keep overlap only if the new chunk fits
        if len(new_chunk) <= chunk_size:
            current_chunk = new_chunk
        else:
            current_chunk = sentence_tokens

    else:
        current_chunk.extend(separator_tokens)
        current_chunk.extend(sentence_tokens)

    last_sentence_tokens = sentence_tokens


# Save the final chunk
if current_chunk:
    chunks.append(current_chunk)


print("\n" + "=" * 50)
print("SENTENCE-AWARE CHUNKING WITH OVERLAP")
print("=" * 50)

print("Chunk size limit:", chunk_size)
print("Total sentences:", len(sentences))
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(encoding.decode(chunk))
    print("Token count:", len(chunk))


# ==========================================
# 5. Validate sentence-aware chunks
# ==========================================

print("\n" + "=" * 50)
print("CHUNK VALIDATION")
print("=" * 50)

all_chunks_valid = True

for index, chunk in enumerate(chunks, start=1):

    token_count = len(chunk)

    if token_count > chunk_size:
        all_chunks_valid = False
        print(f"Chunk {index}: INVALID ({token_count} tokens)")
    else:
        print(f"Chunk {index}: VALID ({token_count} tokens)")

print("\nAll chunks valid:", all_chunks_valid)

# ==========================================
# 5. Validate sentence-aware chunks
# ==========================================

print("\n" + "=" * 50)
print("CHUNK VALIDATION")
print("=" * 50)

all_chunks_valid = True

for index, chunk in enumerate(chunks, start=1):

    token_count = len(chunk)

    if token_count > chunk_size:
        all_chunks_valid = False
        print(
            f"Chunk {index}: INVALID "
            f"({token_count} tokens)"
        )
    else:
        print(
            f"Chunk {index}: VALID "
            f"({token_count} tokens)"
        )

print("\nAll chunks valid:", all_chunks_valid)

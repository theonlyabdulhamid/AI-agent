from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embedding(text):
    vector = model.encode(text)
    return vector


# result = generate_embedding("I love programming")
# print(result.shape)
# print(result[:5])
def generate_embeddings(chunks):
    embedded = []
    for chunk in chunks:
        embedded.append(generate_embedding(chunk))
    return embedded

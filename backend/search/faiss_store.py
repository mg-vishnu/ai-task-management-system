import faiss
import numpy as np
import os

dimension = 384

if os.path.exists("faiss.index"):
    index = faiss.read_index(
        "faiss.index"
    )
else:
    index = faiss.IndexFlatL2(
        dimension
    )


def add_document(embedding):

    vector = np.array(
        [embedding]
    ).astype("float32")

    index.add(vector)

    faiss.write_index(
        index,
        "faiss.index"
    )


def search_document(
    embedding,
    top_k=5
):

    vector = np.array(
        [embedding]
    ).astype("float32")

    distances, indices = index.search(
        vector,
        top_k
    )

    return indices
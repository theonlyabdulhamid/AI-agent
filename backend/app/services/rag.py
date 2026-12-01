from app.services.retrieval import retrieve_chunks


def build_context(question):
    results = retrieve_chunks(question)

    documents = results["documents"][0]

    context = "\n\n".join(documents)

    return context

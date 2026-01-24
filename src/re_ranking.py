from sentence_transformers import CrossEncoder
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
def rerank_chunks(qry, chuks, topn):
    pairs = [(qry, chuk) for chuk in chuks]
    scr = reranker.predict(pairs)
    ranked = sorted(
        zip(chuks, scr),
        key=lambda x: x[1],
        reverse=True
    )
    topchuks = [chuk for chuk, _ in ranked[:topn]]
    return topchuks

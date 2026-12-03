def summarize (*scores,**meta):
    avg = sum(scores) / len(scores)
    return{"average":avg, "details": meta}
print(summarize(90, 80, 70, subject="math",turn=1))

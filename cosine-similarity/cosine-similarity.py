import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    
    norm_a = euclidian_norm(a)
    norm_b = euclidian_norm(b)

    dot_pr = dot_prod(a, b)

    if (norm_a * norm_b) == 0:
        return 0
    
    return dot_pr / (norm_a * norm_b)

def dot_prod(a, b):
    return sum([i * j for i, j in zip(a, b)])

def euclidian_norm(vec):
    norm = 0
    for i in vec:
        norm += i ** 2
    return norm ** 0.5
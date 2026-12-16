import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """

    combs = math.factorial(n) / (math.factorial(k) * math.factorial(n - k))
    pmf = combs * p ** k * (1 - p) ** (n - k)

    cdf = 0
    for i in range(k + 1):
        combs = math.factorial(n) / (math.factorial(i) * math.factorial(n - i))
        cdf += combs * p ** i * (1 - p) ** (n - i)

    return {"pmf": pmf, "cdf": cdf}
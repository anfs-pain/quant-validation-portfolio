"""Seeded synthetic example of a drift-controlled permutation test."""
import argparse
import json
import math
import random
import statistics

def synthetic_prices(seed, count=240):
    rng = random.Random(seed)
    prices = [100.]
    for _ in range(count):
        prices.append(prices[-1] * math.exp(rng.gauss(.0004, .011)))
    return prices

def increments(prices):
    if len(prices) < 3 or any(not math.isfinite(x) or x <= 0 for x in prices):
        raise ValueError("at least three positive finite prices required")
    return [math.log(b/a) for a,b in zip(prices,prices[1:])]

def center(values):
    drift = statistics.fmean(values)
    return [r-drift for r in values]

def serial_score(values):
    """Scale-free lag-one score; rejects zero-variance inputs."""
    denominator = sum(a*a for a in values)
    if denominator == 0:
        raise ValueError("zero variation")
    return sum(a*b for a,b in zip(values,values[1:])) / denominator

def permutation_test(values, trials=499, seed=73):
    if type(trials) is not int or not 1 <= trials <= 50000 or len(values) < 3:
        raise ValueError("invalid trials or too few observations")
    rng = random.Random(seed)
    adjusted = center(values)
    observed = serial_score(adjusted)
    at_least = 0
    for _ in range(trials):
        surrogate = list(adjusted)
        rng.shuffle(surrogate)
        at_least += abs(serial_score(surrogate)) >= abs(observed)
    return {"synthetic": True, "observations": len(values), "observed_score": observed,
            "permutations": trials, "two_sided_p_value": (at_least+1)/(trials+1)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=73)
    parser.add_argument("--trials", type=int, default=499)
    args = parser.parse_args()
    print(json.dumps(permutation_test(increments(synthetic_prices(args.seed)),
                                      args.trials, args.seed), indent=2))

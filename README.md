# Quant Validation · Portfolio Edition

A standalone example of drift-controlled permutation testing, a method used in the private V6B.2 validation work. It uses generated prices and a simple lag-one score instead of the original strategy objective.

## Architecture

```mermaid
flowchart LR
  A[Seeded synthetic prices] --> B[Log increments]
  B --> C[Center sample]
  C --> D[Observed serial score]
  C --> E[Shuffle and score]
  D --> F[Monte Carlo p-value]
  E --> F
```

## Run locally

Python 3.10 or newer. From this directory:

```sh
python demo.py --seed 73 --trials 499
```

## Tests

```sh
python -m unittest -v
```

## Scope

Unrestricted shuffling assumes exchangeability under the null. Use a null suited to the data for temporal dependence or heteroskedasticity. No original data, strategy, model or performance results are included.

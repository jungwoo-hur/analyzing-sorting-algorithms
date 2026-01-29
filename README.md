# Experimental Evaluation of Sorting Algorithms

This project experimentally evaluates the real-world performance of
several classic and advanced sorting algorithms, with a focus on
Shellsort gap sequences and hybrid sorting strategies.

The goal is to compare theoretical expectations with empirical results
under controlled experimental conditions.

---

## Overview
Sorting algorithms are a fundamental topic in computer science, with
well-known theoretical time complexities.
However, practical performance often depends on constant factors,
data distribution, and implementation details.

This project implements multiple sorting algorithms and evaluates
their running times experimentally to study these effects.

---

## Implemented Algorithms

### Basic Sorting Algorithms
- **Insertion Sort**
- **Merge Sort**

Insertion Sort serves as a baseline for small inputs, while Merge Sort
provides a stable `O(n log n) ` comparison point.

---

### Shellsort Variants
Shellsort performance is highly sensitive to the choice of gap sequence.
This project implements and compares the following gap sequences:

- **Original Shell sequence**  
  `⌊n / 2^k⌋, ..., 1` for `k = 1, 2, ..., log n`

- **A083318 sequence**  
  `2^k + 1`, ordered from the largest value less than `n` down to `1`

- **A003586 sequence**  
  Values of the form `2^p · 3^q`, ordered from largest to smallest

- **A003462 sequence**  
  Reverse-ordered sequence starting from the largest value less than `n`

These variants allow empirical comparison of how different gap choices
affect Shellsort efficiency.

---

### Hybrid Sort
Hybrid sorting strategies combine the strengths of multiple algorithms.
This project implements hybrid sorts that switch between Merge Sort
and Insertion Sort based on a threshold `H`, where:

- `H = n^0.25`
- `H = n^0.5`
- `H = n^0.75`

The objective is to evaluate how different threshold choices impact
overall performance.

---

## Experimental Setup
- Input sizes tested: multiple values of `n`
- Random input arrays generated for each size
- Multiple trials conducted per configuration
- Running times averaged to reduce randomness effects

---


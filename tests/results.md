# Test Results

Script: `count_words.py`  
Purpose: Counts occurrences of the words `copilot` and `agent` in a file and reports PASS or FAIL against an expected count.

## Input Files

| File | Expected count (each word) | Lines |
|------|---------------------------|-------|
| `input_50.txt`  | 50  | 10 |
| `input_100.txt` | 100 | 20 |
| `input_250.txt` | 250 | 50 |

## Results

| File | `copilot` count | `agent` count | Result |
|------|----------------|--------------|--------|
| `input_50.txt`  | 50  | 50  | **PASS** |
| `input_100.txt` | 100 | 100 | **PASS** |
| `input_250.txt` | 250 | 250 | **PASS** |

All three test cases **PASS**.

#!/usr/bin/env python3
"""
count_words.py - Count occurrences of 'copilot' and 'agent' in a file
and report PASS or FAIL based on an expected count.

Usage:
    python3 count_words.py <filename> <expected_count>
"""

import sys
import re


def count_word(text, word):
    return len(re.findall(r'\b' + re.escape(word) + r'\b', text, re.IGNORECASE))


def check_file(filename, expected):
    with open(filename, 'r') as f:
        text = f.read()

    copilot_count = count_word(text, 'copilot')
    agent_count = count_word(text, 'agent')

    copilot_pass = copilot_count == expected
    agent_pass = agent_count == expected
    overall = 'PASS' if (copilot_pass and agent_pass) else 'FAIL'

    print(f"File: {filename}")
    print(f"  Expected: {expected}")
    print(f"  'copilot' count: {copilot_count} -> {'PASS' if copilot_pass else 'FAIL'}")
    print(f"  'agent'   count: {agent_count} -> {'PASS' if agent_pass else 'FAIL'}")
    print(f"  Overall: {overall}")
    return overall == 'PASS'


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <filename> <expected_count>")
        sys.exit(1)

    filename = sys.argv[1]
    expected = int(sys.argv[2])
    success = check_file(filename, expected)
    sys.exit(0 if success else 1)

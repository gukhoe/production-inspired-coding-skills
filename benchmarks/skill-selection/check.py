"""Rank skill descriptions against fixed requests using local TF-IDF cosine similarity."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
STOP = set('a an and are as at be before by can each for from how in is it of on or our the their this to use we what when which who with'.split())


def words(text):
    return Counter(word for word in re.findall('[a-z]+', text.lower()) if word not in STOP)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ref', help='Read descriptions from this local Git revision')
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name('cases.json').read_text())
    documents = {}
    for name, _ in cases:
        path = f'skills/{name}/SKILL.md'
        source = (subprocess.check_output(['git', 'show', f'{args.ref}:{path}'], cwd=ROOT).decode()
                  if args.ref else (ROOT / path).read_text(encoding='utf-8'))
        documents[name] = words(re.search(r'^description: (.+)$', source, re.M)[1])
    idf = {w: 1 + math.log((1 + len(documents)) / (1 + sum(w in d for d in documents.values())))
           for d in documents.values() for w in d}

    def vector(text):
        return {w: n * idf[w] for w, n in text.items() if w in idf}

    def norm(v):
        return math.sqrt(sum(x * x for x in v.values()))

    correct = 0
    for expected, prompt in cases:
        q = vector(words(prompt))
        scores = {}
        for name, doc in documents.items():
            v = vector(doc)
            scores[name] = sum(x * v.get(w, 0) for w, x in q.items()) / (norm(q) * norm(v) or 1)
        best = max(scores.values())
        winners = [name for name, score in scores.items() if score == best and score > 0]
        correct += winners == [expected]
        print(expected, '=>', ', '.join(winners) or 'unmatched')
    print(f'{correct}/{len(cases)} unique first choices')


if __name__ == '__main__':
    main()

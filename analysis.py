"""Recalculate descriptive counts from final Appendix B coding."""
import csv
from collections import Counter
from pathlib import Path
with (Path(__file__).parent / 'study_coding.csv').open(encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
n = len(rows)
assert n == 35
print('Studies:', n)
print('Publication years:', dict(sorted(Counter(r['Year'] for r in rows).items())))
print('Exact domain regions:', Counter(r['Domain'] for r in rows))
print('Domain totals:', {k:sum(k in r['Domain'] for r in rows) for k in 'ABC'})
print('Method codes:', Counter(k for r in rows for k in r['Method'].split()))
print('Application codes:', Counter(r['App.'] for r in rows))
for i in range(4):
    print('Q'+str(i+1), Counter(r['Q1–Q4'].replace(' ', '')[i] for r in rows))

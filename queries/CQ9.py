#!/usr/bin/env python3
"""
CQ9.py -- Which metal or alloy materials are recorded as the input of the excavated objects?

Usage:
    python CQ9.py
"""
import os
from rdflib import Graph

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = HERE if os.path.exists(os.path.join(HERE, 'BCSO.ttl')) else os.path.abspath(os.path.join(HERE, '..'))

QUERY = """PREFIX bcso: <https://w3id.org/BCSO#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?materialLabel (COUNT(DISTINCT ?object) AS ?objectCount)
WHERE {
  ?object a ?objectType .
  ?objectType rdfs:subClassOf* bcso:ExcavatedObject .
  ?object bcso:isComposedOf ?material .
  ?material a ?materialType .
  ?materialType rdfs:subClassOf* bcso:MetalMaterial .
  ?material rdfs:label ?materialLabel .
  FILTER(LANG(?materialLabel) = "en")
}
GROUP BY ?materialLabel
ORDER BY DESC(?objectCount)
"""


def main():
    g = Graph()
    g.parse(os.path.join(V2, 'BCSO.ttl'), format='turtle')
    g.parse(os.path.join(V2, 'BCSO_Xiaomintun.ttl'), format='turtle')

    res = g.query(QUERY)
    rows = list(res)
    print('Which metal or alloy materials are recorded as the input of the excavated objects?')
    print('-' * 72)
    print(' | '.join(str(v) for v in res.vars))
    print('-' * 72)
    for r in rows:
        print(' | '.join(str(x) for x in r))
    print('-' * 72)
    print(f'{len(rows)} row(s)')


if __name__ == '__main__':
    main()

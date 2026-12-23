#!/usr/bin/env python3
"""
CQ10.py -- Which production technologies are recorded for the objects whose metal input is documented?

Usage:
    python CQ10.py
"""
import os
from rdflib import Graph

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = HERE if os.path.exists(os.path.join(HERE, 'BCSO.ttl')) else os.path.abspath(os.path.join(HERE, '..'))

QUERY = """PREFIX bcso: <https://w3id.org/BCSO#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?materialLabel ?techLabel (COUNT(DISTINCT ?object) AS ?objectCount)
WHERE {
  ?object a ?objectType .
  ?objectType rdfs:subClassOf* bcso:ExcavatedObject .
  ?object bcso:isComposedOf ?material .
  ?material a ?materialType .
  ?materialType rdfs:subClassOf* bcso:MetalMaterial .
  ?object (bcso:featureInvolvesTechnique|bcso:objectInvolvesTechnique) ?tech .
  ?material rdfs:label ?materialLabel .
  ?tech rdfs:label ?techLabel .
  FILTER(LANG(?materialLabel) = "en")
  FILTER(LANG(?techLabel) = "en")
}
GROUP BY ?materialLabel ?techLabel
ORDER BY ?materialLabel ?techLabel
"""


def main():
    g = Graph()
    g.parse(os.path.join(V2, 'BCSO.ttl'), format='turtle')
    g.parse(os.path.join(V2, 'BCSO_Xiaomintun.ttl'), format='turtle')

    res = g.query(QUERY)
    rows = list(res)
    print('Which production technologies are recorded for the objects whose metal input is documented?')
    print('-' * 72)
    print(' | '.join(str(v) for v in res.vars))
    print('-' * 72)
    for r in rows:
        print(' | '.join(str(x) for x in r))
    print('-' * 72)
    print(f'{len(rows)} row(s)')


if __name__ == '__main__':
    main()

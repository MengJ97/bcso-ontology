#!/usr/bin/env python3
"""
BCSO Competency Question 7: Which furnace technologies are evidenced by the site's furnace assemblage?

Source: Appendix B of "Bronze Casting Site Ontology: A bilingual ontology for
        modeling bronze casting production in ancient China"
        (Jiang M, Huang M, Chen K. PeerJ Computer Science, manuscript ID 150181,
        under review)

Packaged as a .py file for machine-readable execution per PeerJ Computer
Science's code-format requirement (DOCX not accepted).

Usage:
    python CQ7.py
Requires: rdflib (pip install rdflib)
Loads:   BCSO.ttl (core ontology schema, TBox)
         BCSO_Xiaomintun.ttl (instance data, ABox — 137 entities)

The original SPARQL from Appendix B is included below as a comment for
reference and for users running it in Protégé's Snap-SPARQL or similar
tools. The execution logic uses rdflib's native API for cross-platform
reliability (rdflib's SPARQL engine has known issues matching language-
tagged literals in multi-pattern JOINs).
"""

# === Original SPARQL from Appendix B (reference, for Protégé users) ===
ORIGINAL_SPARQL = """
PREFIX bcso: <https://w3id.org/BCSO#>
PREFIX rdfs: <http://www.w3.org/2001/rdf-schema#>

SELECT ?furnaceType (COUNT(?furnace) AS ?count)
WHERE {
?furnace bcso:excavatedFrom ?feature .
?furnace a ?furnaceType .
FILTER(?furnaceType IN (bcso:ClayStripBuiltFurnace, bcso:ClayPiledFurnace))
}
GROUP BY ?furnaceType
"""


def get_labels(graph, subject):
    """All rdfs:label values of a subject (zh first, then en), formatted as "text"@lang.

    The SPARQL published in Appendix B selects ?label and therefore returns one
    row per language variant; this helper reproduces that behaviour exactly.
    Falls back to the prefixed IRI when the subject carries no label.
    """
    from rdflib import URIRef
    labels = list(graph.objects(subject, URIRef('http://www.w3.org/2000/01/rdf-schema#label')))
    if not labels:
        return [str(subject).replace('https://w3id.org/BCSO#', 'bcso:')]
    order = {'zh': 0, 'en': 1}

    def sort_key(lv):
        return (order.get((lv.language or '').lower(), 2), str(lv))

    out = []
    for lv in sorted(labels, key=sort_key):
        out.append(f'"{lv}"@{lv.language}' if lv.language else str(lv))
    return out


def main():
    from rdflib import Graph, URIRef
    from pathlib import Path

    # Locate ontology files relative to this script's directory
    here = Path(__file__).parent
    g = Graph()
    g.parse(str(here / "BCSO.ttl"), format="turtle")
    g.parse(str(here / "BCSO_Xiaomintun.ttl"), format="turtle")

    print(f"BCSO Competency Question 7")
    print(f"Question: Which furnace technologies are evidenced by the site's furnace assemblage?")
    print("=" * 70)

    # CQ7: Furnace technologies (count by type)
    rdf_type = URIRef('http://www.w3.org/1999/02/22-rdf-syntax-ns#type')

    counts = {}
    for cls in [URIRef('https://w3id.org/BCSO#ClayStripBuiltFurnace'),
                URIRef('https://w3id.org/BCSO#ClayPiledFurnace')]:
        n = len(list(g.subjects(rdf_type, cls)))
        counts[str(cls).replace('https://w3id.org/BCSO#', 'bcso:')] = n

    results = sorted(counts.items(), key=lambda x: -x[1])
    print("furnaceType | count")
    print("-" * 70)
    for ft, n in results:
        print(f"{ft} | {n}")

    print(f"\nTotal rows: " + str(len(results)))


if __name__ == "__main__":
    main()

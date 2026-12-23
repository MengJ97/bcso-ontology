#!/usr/bin/env python3
"""
BCSO Competency Question 3: Which production technologies are associated with the site's casting features?

Source: Appendix B of "Bronze Casting Site Ontology: A bilingual ontology for
        modeling bronze casting production in ancient China"
        (Jiang M, Huang M, Chen K. PeerJ Computer Science, manuscript ID 150181,
        under review)

Packaged as a .py file for machine-readable execution per PeerJ Computer
Science's code-format requirement (DOCX not accepted).

Usage:
    python CQ3.py
Requires: rdflib (pip install rdflib)
Loads:   BCSO.ttl (core ontology schema, TBox)
         BCSO_Xiaomintun.ttl (instance data, ABox — 138 entities)

The original SPARQL from Appendix B is included below as a comment for
reference and for users running it in Protégé's Snap-SPARQL or similar
tools. The execution logic uses rdflib's native API for cross-platform
reliability (rdflib's SPARQL engine has known issues matching language-
tagged literals in multi-pattern JOINs).
"""

# === Original SPARQL from Appendix B (reference, for Protégé users) ===
ORIGINAL_SPARQL = """
PREFIX bcso: <https://w3id.org/BCSO#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT DISTINCT ?tech ?label (COUNT(DISTINCT ?obj) AS ?objCount)
WHERE {
bcso:XiaomintunSite bcso:hasFeature ?feature .
?obj bcso:excavatedFrom ?feature .
?obj (bcso:featureInvolvesTechnique|bcso:objectInvolvesTechnique) ?tech .
?tech rdfs:label ?label .
}
GROUP BY ?tech ?label ORDER BY DESC(?objCount)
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
    base = here if (here / "BCSO.ttl").exists() else here.parent
    g = Graph()
    g.parse(str(base / "BCSO.ttl"), format="turtle")
    g.parse(str(base / "BCSO_Xiaomintun.ttl"), format="turtle")

    print(f"BCSO Competency Question 3")
    print(f"Question: Which production technologies are associated with the site's casting features?")
    print("=" * 70)

    # CQ3: Production technologies associated with site's casting features
    site = URIRef('https://w3id.org/BCSO#XiaomintunSite')
    has_feature = URIRef('https://w3id.org/BCSO#hasFeature')
    excavated = URIRef('https://w3id.org/BCSO#excavatedFrom')
    involves = [URIRef('https://w3id.org/BCSO#involvesTechnique'),
                 URIRef('https://w3id.org/BCSO#featureInvolvesTechnique'),
                 URIRef('https://w3id.org/BCSO#objectInvolvesTechnique')]

    tech_counts = {}
    for feat in g.objects(site, has_feature):
        for obj in g.subjects(excavated, feat):
            for tech in [x for p in involves for x in g.objects(obj, p)]:
                t = str(tech).replace('https://w3id.org/BCSO#', 'bcso:')
                for label in get_labels(g, tech):
                    key = (t, label)
                    tech_counts[key] = tech_counts.get(key, 0) + 1

    results = sorted(tech_counts.items(), key=lambda x: -x[1])
    print("tech | label | objCount")
    print("-" * 70)
    for (t, l), c in results:
        print(f"{t} | {l} | {c}")

    print(f"\nTotal rows: " + str(len(results)))


if __name__ == "__main__":
    main()

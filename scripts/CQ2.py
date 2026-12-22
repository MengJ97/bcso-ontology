#!/usr/bin/env python3
"""
BCSO Competency Question 2: What is the typological distribution of anthropogenic features at the Xiaomintun site?

Source: Appendix B of "Bronze Casting Site Ontology: A bilingual ontology for
        modeling bronze casting production in ancient China"
        (Jiang M, Huang M, Chen K. PeerJ Computer Science, manuscript ID 150181,
        under review)

Packaged as a .py file for machine-readable execution per PeerJ Computer
Science's code-format requirement (DOCX not accepted).

Usage:
    python CQ2.py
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

SELECT ?featureType (COUNT(?feature) AS ?count)
WHERE {
bcso:XiaomintunSite bcso:hasFeature ?feature .
?feature a ?featureType .
?featureType rdfs:subClassOf* bcso:AnthropogenicFeature .
FILTER(?featureType != bcso:AnthropogenicFeature)
}
GROUP BY ?featureType
ORDER BY DESC(?count)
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

    print(f"BCSO Competency Question 2")
    print(f"Question: What is the typological distribution of anthropogenic features at the Xiaomintun site?")
    print("=" * 70)

    # CQ2: Typological distribution of AnthropogenicFeature subclasses
    site = URIRef('https://w3id.org/BCSO#XiaomintunSite')
    anthro = URIRef('https://w3id.org/BCSO#AnthropogenicFeature')
    has_feature = URIRef('https://w3id.org/BCSO#hasFeature')
    rdf_type = URIRef('http://www.w3.org/1999/02/22-rdf-syntax-ns#type')
    rdfs_sub = URIRef('http://www.w3.org/2000/01/rdf-schema#subClassOf')

    # Pre-compute: all subclasses (transitive) of AnthropogenicFeature
    def get_subclasses(cls):
        subs = {cls}
        changed = True
        while changed:
            changed = False
            new_subs = set()
            for s, _, o in g.triples((None, rdfs_sub, None)):
                if o in subs and s not in subs:
                    new_subs.add(s)
            if new_subs:
                subs |= new_subs
                changed = True
        return subs
    subclasses = get_subclasses(anthro)
    subclasses.discard(anthro)  # exclude the root

    # Count by type
    counts = {}
    for feat in g.objects(site, has_feature):
        for t in g.objects(feat, rdf_type):
            if t in subclasses:
                counts[str(t).replace('https://w3id.org/BCSO#', 'bcso:')] = counts.get(str(t).replace('https://w3id.org/BCSO#', 'bcso:'), 0) + 1

    results = sorted(counts.items(), key=lambda x: -x[1])
    print("featureType | count")
    print("-" * 70)
    for ft, c in results:
        print(f"{ft} | {c}")

    print(f"\nTotal rows: " + str(len(results)))


if __name__ == "__main__":
    main()

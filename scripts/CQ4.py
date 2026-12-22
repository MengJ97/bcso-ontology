#!/usr/bin/env python3
"""
BCSO Competency Question 4: What is the artefact assemblage recovered from pit H31?

Source: Appendix B of "Bronze Casting Site Ontology: A bilingual ontology for
        modeling bronze casting production in ancient China"
        (Jiang M, Huang M, Chen K. PeerJ Computer Science, manuscript ID 150181,
        under review)

Packaged as a .py file for machine-readable execution per PeerJ Computer
Science's code-format requirement (DOCX not accepted).

Usage:
    python CQ4.py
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

SELECT ?object ?type ?label
WHERE {
?object bcso:excavatedFrom bcso:Xiaomintun2000AGH31 .
?object a ?type .
?type rdfs:subClassOf* bcso:ExcavatedObject .
?object rdfs:label ?label .
}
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

    print(f"BCSO Competency Question 4")
    print(f"Question: What is the artefact assemblage recovered from pit H31?")
    print("=" * 70)

    # CQ4: Artefact assemblage recovered from pit H31 (Xiaomintun2000AGH31)
    pit = URIRef('https://w3id.org/BCSO#Xiaomintun2000AGH31')
    excavated = URIRef('https://w3id.org/BCSO#excavatedFrom')
    exc_obj = URIRef('https://w3id.org/BCSO#ExcavatedObject')
    rdf_type = URIRef('http://www.w3.org/1999/02/22-rdf-syntax-ns#type')
    rdfs_sub = URIRef('http://www.w3.org/2000/01/rdf-schema#subClassOf')

    # Pre-compute subclasses of ExcavatedObject
    def get_subclasses(cls):
        subs = {cls}
        changed = True
        while changed:
            changed = False
            for s, _, o in g.triples((None, rdfs_sub, None)):
                if o in subs and s not in subs:
                    subs.add(s)
                    changed = True
        return subs
    subclasses = get_subclasses(exc_obj)

    results = []
    for obj in g.subjects(excavated, pit):
        for t in g.objects(obj, rdf_type):
            if t in subclasses:
                for label in get_labels(g, obj):
                    results.append((str(obj).replace('https://w3id.org/BCSO#', 'bcso:'),
                                    str(t).replace('https://w3id.org/BCSO#', 'bcso:'),
                                    label))

    print("object | type | label")
    print("-" * 70)
    for o, t, l in results:
        print(f"{o} | {t} | {l}")

    print(f"\nTotal rows: " + str(len(results)))


if __name__ == "__main__":
    main()

# Bronze Casting Site Ontology (BCSO)

**BCSO：面向古代中国青铜铸造生产的双语本体** · v1.2

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Version: 1.2](https://img.shields.io/badge/version-1.2-blue.svg)]()
[![Persistent URI](https://img.shields.io/badge/URI-https://w3id.org/BCSO-orange.svg)](https://w3id.org/BCSO)

---

## 📖 Description

**Bronze Casting Site Ontology (BCSO)** is a bilingual (Chinese–English) domain ontology for systematically representing knowledge about **bronze casting production sites in ancient China**. Anchored to the international cultural-heritage reference ontology **CIDOC Conceptual Reference Model (CIDOC CRM; ISO 21127)**, BCSO captures the production chain of ancient Chinese bronze casting across six core modules:

| Module | Coverage |
|---|---|
| `CastingSite` | Production locales and their characteristics (workshop vs. integrated smelting–casting sites) |
| `AnthropogenicFeature` | Workshop facilities, activity areas (pits, kilns, furnaces, platforms, surfaces) |
| `ExcavatedObject` | Tools, raw materials, products, and production waste |
| `ProductionTechnology` | Smelting, mold-making, casting, heat-treatment, and surface-treatment techniques |
| `MetalMaterial` | Alloy recipes and raw materials (Cu-based, Sn, Pb, etc.) |
| `SpaceTimeActivity` | Period, administrative region, excavation activity, archaeological organization |

BCSO enables **interoperable, machine-readable documentation** of bronze-casting-site data and supports **SPARQL-based archaeological reasoning** across heterogeneous excavation reports and laboratory datasets.

### Ontology statistics (v1.2)

**Schema (TBox)**

| Metric | Count |
|---|---|
| Domain-specific classes | 91 |
| CIDOC CRM classes (imported) | 9 |
| **Total classes** | **100** |
| Domain-specific object properties | 16 |
| CIDOC CRM object properties (imported) | 7 |
| **Total object properties** | **23** |
| Data properties | 5 |
| `rdfs:subClassOf` axioms | 91 |
| `rdfs:subPropertyOf` axioms | 16 |
| `rdfs:domain` axioms | 18 |
| `rdfs:range` axioms | 21 |
| DL expressivity | ALCHIQ(D) |

**Instances (ABox)**

| Metric | Count |
|---|---|
| Instance entities (Xiaomintun case study) | 138 |
| Object-property assertions | 331 |
| Data-property assertions | 102 |
| **Total instance-level assertions** | **433** |

### Structural metrics (TBox)

Computed with a local implementation of the OntoMetrics metric definitions; the formulas were checked against the definitions in B. Lantow (2016), and the resulting counts cross-checked against the class, property and axiom declarations in the ontology file.

| Metric | Value |
|---|---|
| Inheritance richness | 1.000 |
| Attribute richness | 0.055 |
| Relationship richness | 0.150 |
| Class/relation ratio | 5.688 |
| Maximum inheritance depth | 5 |
| Average inheritance depth | 2.69 |

---

## 📦 Dataset Information

This repository contains the BCSO ontology schema and a real-world instance dataset from the Xiaomintun Shang Dynasty casting workshop.

| File | Format | Size | Description |
|---|---|---|---|
| `BCSO.ttl` | Turtle | ~49 KB | Core ontology schema (TBox). 100 classes, 23 object properties, 5 data properties. |
| `BCSO_Xiaomintun.ttl` | Turtle | ~115 KB | Instance data (ABox). 138 entities from the Xiaomintun casting workshop. Imports `BCSO.ttl`. |
| `bcso.owl` | OWL/XML | ~148 KB | Same ontology (TBox + ABox) in OWL/XML format, distributed via [Release v1.2](https://github.com/MengJ97/bcso-ontology/releases/tag/v1.2). |
| `queries/` | Python | 10 files | Example SPARQL queries over the ontology and instance data. |
| `LICENSE` | Plain text | 11 KB | CC BY 4.0 license text. |

**External data sources** for the case study (excavation publications, not redistributed):

- Yue Z. *et al.* (2006/2007/2008), excavation reports of the Xiaomintun Shang bronze foundry site at Yinxu.
- Zhouyuan Archaeological Team (2011), excavation of the Zhouyuan bronze-casting remains.

---

## 🚀 Usage Instructions

### 1. Loading the ontology

**Option A — Protégé (recommended for browsing)**

1. Download [`BCSO.ttl`](https://raw.githubusercontent.com/MengJ97/bcso-ontology/main/BCSO.ttl) (or use `bcso.owl` from [Release v1.2](https://github.com/MengJ97/bcso-ontology/releases/tag/v1.2)).
2. Open in Protégé 5.6.5 (`File → Open...`).
3. Inspect the class hierarchy via the **OntoGraf** plugin.
4. Use the **ELK** or **HermiT** reasoner (`Reasoner → Start reasoner`) to classify the ontology.

**Option B — rdflib (Python, for SPARQL queries)**

```python
from rdflib import Graph

# Load the core ontology
g = Graph()
g.parse("BCSO.ttl", format="turtle")

# Load the instance data (imports BCSO.ttl)
g.parse("BCSO_Xiaomintun.ttl", format="turtle")

# Example SPARQL — count instances by class
q = """
SELECT ?class (COUNT(?inst) AS ?n) WHERE {
  ?inst a ?class .
  FILTER (STRSTARTS(STR(?class), "https://w3id.org/BCSO#"))
}
GROUP BY ?class
ORDER BY DESC(?n)
"""
for row in g.query(q):
    print(f"{row['class']}: {row['n']}")
```

### 2. Example queries

The [`queries/`](./queries) directory contains ten executable SPARQL query scripts (`CQ1.py`–`CQ10.py`) covering the main query patterns over this ontology: site–workshop structure, feature classification, technology–feature association, object provenance, furnace dimensions, object classification, furnace-technology distribution, and chronological attribution, metal and alloy materials recorded as production input, and the production technologies associated with that input. Each script loads the ontology and instance data itself and prints the result set, so they can be run directly:

```bash
python queries/CQ1.py
```

### 3. Online browsing

The ontology resolves at the persistent URI <https://w3id.org/BCSO>, which redirects to this repository's interactive Protégé-generated documentation (HTML index in `contents.html`).

---

## 🔧 Requirements

**To browse the ontology:**

- [Protégé 5.6.5+](https://protege.stanford.edu/) (free, open-source, cross-platform)
- Reasoner plugin: ELK or HermiT (bundled with Protégé)
- OntoGraf plugin for the class hierarchy diagram

**To run the queries and scripts:**

- Python 3.8+
- `rdflib` (`pip install rdflib`)

**For reasoning and DL expressivity analysis:**

- OWL API 4.5.29 (Java) — required for the `ALCHIQ(D)` analysis
- NEOntometrics (or a local owlready2 reproduction of the OntoMetrics formulas) — for the structural metrics above

---

## 🤔 Methodology

**Ontology engineering.** BCSO was built following an iterative lifecycle informed by established methodologies such as METHONTOLOGY, the Noy & McGuinness guide, and ISO 1087/704 terminology principles. The class hierarchy is Aristotelian (genus–differentia), with intermediate classes retained so that the upper structure can be specialized for further sites without alteration. Each class belongs to exactly one of the six modules; module membership follows a single rule — a class belongs to the module of its nearest ancestor that is a module root.

**Formalization.** All classes and properties carry bilingual labels (Chinese and English) and, where a term has an established definition in the archaeological literature, an `rdfs:comment` stating it. The vocabulary is derived from published Chinese archaeological terminology rather than from ad-hoc naming. The core classes are aligned to CIDOC CRM using a hierarchical correspondence and layered processing strategy, so that the most precise CIDOC CRM entity is used for each domain class.

**Validation.** The ontology was checked with two independent reasoners (ELK and HermiT), with a structural-metric analysis, and by manual inspection of the domain, range and parent-property declarations against the ontology file. All 433 instance-level assertions were checked against those declarations.

**Instance data.** The Xiaomintun instance base was extracted from published excavation reports and encoded against the ontology's class and property definitions. The `queries/` directory reproduces the main query results directly from the deposited files.

---

## 📎 Citations

If you use BCSO in academic work, please cite the associated publication:

> Jiang M, Huang M, Chen K. (2026). *Bronze Casting Site Ontology: A bilingual ontology for modeling bronze casting production in ancient China*. PeerJ Computer Science. (Manuscript ID 150181, under review)

BibTeX:

```bibtex
@article{Jiang2026BCSO,
  author  = {Jiang, Meng and Huang, Mingyu and Chen, Kunlong},
  title   = {Bronze Casting Site Ontology: A bilingual ontology for modeling bronze casting production in ancient China},
  journal = {PeerJ Computer Science},
  year    = {2026},
  note    = {Manuscript ID 150181, under review}
}
```

---

## 🎫 License & Contribution Guidelines

### License

The ontology files, the instance data and the query scripts in this repository are released under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**. See [`LICENSE`](./LICENSE) for the full text.

### Contribution Guidelines

Contributions are welcome. Please open an issue first to discuss any substantial change, and keep pull requests focused on a single concern. When proposing changes to the schema, note that they will affect the released instance data and the query scripts.

### Maintainers

- Meng Jiang — <meng.jiang@ustb.edu.cn>
- Mingyu Huang — <claire@ustb.edu.cn>
- Kunlong Chen — <kunlong.chen@ustb.edu.cn>

---

## 🗂 Repository Structure

```
bcso-ontology/
├── README.md                              # This file
├── LICENSE                                # CC BY 4.0 license text
├── BCSO.ttl                               # Core ontology (TBox)
├── BCSO_Xiaomintun.ttl                    # Instance data (ABox, 138 entities)
├── bcso.owl                               # OWL/XML serialization (Release v1.2)
├── contents.html                          # Protégé-generated HTML index
├── annotationproperties/                  # Protégé-generated HTML docs
├── classes/
├── dataproperties/
├── datatypes/
├── css/
├── images/
├── queries/                               # CQ1.py–CQ10.py: example SPARQL queries over this ontology
└── catalog-v001.xml                       # Protégé import catalog
```

---

*Last updated: 2026-12-22*

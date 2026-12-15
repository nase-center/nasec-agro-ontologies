## 📊 Interactive Knowledge Graph Visualization

Explore the live, interactive node-link graph generated directly from our OWL/RDF Turtle files:  
👉 **[Launch Interactive Knowledge Graph (GitHub Pages)](https://nase-center.github.io/nasec-agro-ontologies/)**

```mermaid
graph LR
    Cultivar["🌾 Spring Wheat 'Astana 2'<br/><i>(CropCultivar)</i>"]
    ZoneNorth["🌍 Northern Steppe Zone<br/><i>(320 mm/yr precip.)</i>"]
    ZoneArid["🏜️ Arid Semi-Desert Zone<br/><i>(190 mm/yr precip.)</i>"]
    Pathogen["🦠 Stem Rust<br/><i>(Puccinia graminis)</i>"]
    Verified["✅ NASEC Field Trial<br/><i>(isVerifiedByNASEC: true)</i>"]

    Cultivar -- "recommendedForZone<br/>(Valid: 260mm ≤ 320mm)" --> ZoneNorth
    Cultivar -- "resistantTo" --> Pathogen
    Cultivar -- "verifiedBy" --> Verified
    Cultivar -. "❌ BLOCKED by SHACL<br/>(Water deficit violation)" .-> ZoneArid

    style Cultivar fill:#1e7b48,stroke:#145230,color:#fff
    style ZoneNorth fill:#0a66c2,stroke:#084b8a,color:#fff
    style ZoneArid fill:#b91c1c,stroke:#7f1d1d,color:#fff
    style Pathogen fill:#d97706,stroke:#92400e,color:#fff
    style Verified fill:#374151,stroke:#1f2937,color:#fff
```
> **Figure 1: Neuro-Symbolic Biophysical & Logical Auditing Example (`Cultivar_Astana_2`).**  
> The graph illustrates how NASEC’s SHACL validation layer enforces domain constraints across the $\text{G} \times \text{E} \times \text{M}$ continuum:
> * **Verified Edges (Solid Arrows):** Cultivar *'Astana 2'* (minimum moisture requirement: $260\text{ mm/yr}$) is scientifically valid for the *Northern Steppe Zone* ($320\text{ mm/yr}$), carries verified genetic resistance (`resistantTo`) against *Stem Rust* (*Puccinia graminis*), and holds empirical field-trial certification (`isVerifiedByNASEC: true`).
> * **Blocked Edge (Dashed Red Arrow):** Any downstream recommendation assigning *'Astana 2'* to the *Arid Semi-Desert Zone* ($190\text{ mm/yr}$) is automatically rejected (`❌ BLOCKED by SHACL`) due to a hydrological deficit violation, preventing hallucinated agronomic advice in external LLM/GraphRAG systems.

# NASEC-AgroKG: Formal Ontologies & Neuro-Symbolic Validation for Agricultural AI

<p>
  <code>Status: Reference Specification &amp; Illustrative Prototype</code> &nbsp;·&nbsp;
  <code>Institution: <a href="https://nasec.kz">NASEC Kazakhstan</a></code> &nbsp;·&nbsp;
  <code>Standard: W3C RDF / OWL 2 / SHACL</code>
</p>

**Domain-Verified Agroscientific Knowledge Backbones for Neuro-Symbolic AI, GraphRAG, and Downstream AI Assistants.**

> **Release Note (Reference Prototype):**  
> This repository contains the **architectural reference specification, formal OWL schema, SHACL biophysical constraint shapes, and an illustrative example graph** demonstrating NASEC's knowledge graph auditing methodology. Full-scale empirical knowledge graphs are currently undergoing multi-institute scientific curation across the NASEC research network.

---

## 1. Scientific Motivation

Large Language Models (LLMs) and generative AI assistants frequently generate agronomically invalid or physically impossible recommendations (*domain hallucinations*) when applied to complex agricultural ecosystems.

**NASEC-AgroKG** establishes a rigorous **neuro-symbolic verification layer** providing machine-readable domain ontologies and empirically audited knowledge graphs to ground external AI systems developed by partner computer science laboratories:
* **Hallucination-Bounded GraphRAG:** Grounding domain-specific LLM assistants in verified cultivar registries, phytosanitary protocols, and agroclimatic rules.
* **Biophysical & Logical Auditing:** Filtering neural network predictions against mass-balance, stoichiometric, and hydrological constraints.
* **Structured Multi-Relational Priors:** Providing validated G × E × M (Genotype × Environment × Management) graph structures for Graph Neural Networks (GNNs).

---

## 2. Three-Tier Scientific Validation Protocol

All knowledge graph triples (h, r, t) and ontological axioms undergo formal auditing prior to integration:

1. **Syntactic & Ontological Consistency (OWL 2 / RDFS):** Verifying class hierarchies, domain/range restrictions, and semantic alignment with international standards (FAO AGROVOC, EnvO).
2. **Symbolic & Biophysical Constraint Auditing (SHACL + SPARQL):** Enforcing quantitative agroclimatic thresholds (e.g., Growing Degree Days, minimum precipitation limits) and eliminating logical contradictions (e.g., simultaneous genetic resistance and susceptibility to the same pathogen).
3. **Empirical & Peer-Reviewed Verification:** Ground-truthing relational assertions against multi-year field trials, certified laboratory assays, and national breeding registries.

---

## 3. Repository Architecture

```text
nasec-agro-ontologies/
├── .github/workflows/kg_audit.yml   # Automated CI/CD SHACL validation pipeline
├── ontologies/agro_core_schema.ttl  # Formal core OWL ontology (schema only)
├── shacl_shapes/                    # Biophysical & logical SHACL/SPARQL audit rules
├── examples/                        # Illustrative prototype graphs for demonstration
├── validation/validate_kg.py        # Python validation CLI (rdflib + pySHACL)
├── CITATION.cff                     # Machine-readable academic citation metadata
└── requirements.txt                 # Python environment dependencies
```

---

## 4. Quickstart: Running the Validation Pipeline

### Installation
```bash
git clone https://github.com
cd nasec-agro-ontologies
pip install -r requirements.txt
```

### Execute Scientific Audit on the Illustrative Example
```bash
python validation/validate_kg.py \
  --schema ontologies/agro_core_schema.ttl \
  --data examples/sample_spring_wheat_kg.ttl \
  --shapes shacl_shapes/biophysical_constraints.ttl
```

---

## 5. Collaboration for University AI Laboratories

We invite **Computer Science departments, NLP/GraphRAG teams, and Neuro-Symbolic AI researchers** to:
- Integrate NASEC-validated schemas and SHACL constraint shapes into downstream agricultural assistants.
- Propose additional symbolic constraints or domain benchmark tasks via Pull Requests or joint research tracks.

---

<div align="center">
  <sub><b>National Agrarian Science and Education Center (NASEC) · Astana, Kazakhstan</b></sub>
</div>

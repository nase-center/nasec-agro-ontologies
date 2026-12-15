import argparse
import sys
from pyshacl import validate
from rdflib import Graph

def audit_knowledge_graph(schema_path: str, data_path: str, shapes_path: str) -> bool:
    combined_graph = Graph()
    combined_graph.parse(schema_path, format="turtle")
    combined_graph.parse(data_path, format="turtle")

    shapes_graph = Graph()
    shapes_graph.parse(shapes_path, format="turtle")

    print(f"[INFO] Schema loaded: {schema_path}")
    print(f"[INFO] Data graph loaded: {data_path} (Total triples: {len(combined_graph)})")
    print(f"[INFO] Auditing against SHACL shapes: {shapes_path}")

    conforms, _, results_text = validate(
        data_graph=combined_graph,
        shacl_graph=shapes_graph,
        inference="rdfs",
        abort_on_first=False,
    )

    if conforms:
        print("[PASS] Knowledge graph conforms to all NASEC biophysical and logical constraints.")
        return True

    print("[FAIL] Scientific validation errors detected:\n")
    print(results_text)
    return False

def main() -> None:
    parser = argparse.ArgumentParser(description="NASEC Agricultural Knowledge Graph Auditor")
    parser.add_argument("--schema", required=True, help="Path to OWL ontology (.ttl)")
    parser.add_argument("--data", required=True, help="Path to instance graph (.ttl)")
    parser.add_argument("--shapes", required=True, help="Path to SHACL shapes (.ttl)")
    args = parser.parse_args()

    success = audit_knowledge_graph(args.schema, args.data, args.shapes)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()


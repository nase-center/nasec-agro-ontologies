import argparse
from pathlib import Path
from pyvis.network import Network
from rdflib import Graph, Literal, RDF, RDFS

def build_interactive_graph(schema_path: str, data_path: str, output_html: str) -> None:
    g = Graph()
    g.parse(schema_path, format="turtle")
    g.parse(data_path, format="turtle")

    net = Network(height="750px", width="100%", directed=True, bgcolor="#0d1117", font_color="#ffffff")
    net.barnes_hut(gravity=-4000, central_gravity=0.3, spring_length=180)

    def short_name(uri) -> str:
        text = str(uri)
        if "#" in text:
            return text.split("#")[-1]
        return text.split("/")[-1]

    # Определяем типы узлов для цветовой кодировки
    node_types = {}
    for s, _, o in g.triples((None, RDF.type, None)):
        node_types[str(s)] = short_name(o)

    # Собираем человекочитаемые подписи (rdfs:label)
    labels = {}
    for s, _, o in g.triples((None, RDFS.label, None)):
        labels[str(s)] = str(o)

    color_map = {
        "CropCultivar": "#1e7b48",        # Зеленый (Генотип / Сорт)
        "AgroecologicalZone": "#0a66c2",  # Синий (Среда / Зона)
        "Pathogen": "#d97706",            # Оранжевый (Патоген)
        "Class": "#6b7280",               # Серый (Класс онтологии)
        "DatatypeProperty": "#4b5563",
        "ObjectProperty": "#4b5563",
    }

    added_nodes = set()

    for s, p, o in g:
        pred_name = short_name(p)
        if pred_name in ("type", "label", "comment", "versionInfo", "domain", "range"):
            continue

        s_id = str(s)
        s_label = labels.get(s_id, short_name(s))
        s_type = node_types.get(s_id, "Entity")

        if s_id not in added_nodes:
            net.add_node(
                s_id,
                label=s_label,
                title=f"<b>{s_label}</b><br>Type: {s_type}<br>URI: {s_id}",
                color=color_map.get(s_type, "#3b82f6"),
                size=28 if s_type == "CropCultivar" else 22,
            )
            added_nodes.add(s_id)

        if isinstance(o, Literal):
            lit_id = f"{s_id}_{pred_name}_{o}"
            net.add_node(
                lit_id,
                label=f"{pred_name}: {o}",
                title=f"Attribute: {pred_name} = {o}",
                color="#374151",
                shape="box",
                size=14,
            )
            net.add_edge(s_id, lit_id, label="attribute", color="#6b7280")
        else:
            o_id = str(o)
            o_label = labels.get(o_id, short_name(o))
            o_type = node_types.get(o_id, "Entity")

            if o_id not in added_nodes:
                net.add_node(
                    o_id,
                    label=o_label,
                    title=f"<b>{o_label}</b><br>Type: {o_type}<br>URI: {o_id}",
                    color=color_map.get(o_type, "#3b82f6"),
                    size=22,
                )
                added_nodes.add(o_id)

            net.add_edge(s_id, o_id, label=pred_name, color="#9ca3af", arrows="to")

    Path(output_html).parent.mkdir(parents=True, exist_ok=True)
    net.save_graph(output_html)
    print(f"[INFO] Interactive HTML graph successfully generated at: {output_html}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate interactive HTML visualization from RDF/OWL Turtle files")
    parser.add_argument("--schema", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--output", default="docs/index.html")
    args = parser.parse_args()

    build_interactive_graph(args.schema, args.data, args.output)

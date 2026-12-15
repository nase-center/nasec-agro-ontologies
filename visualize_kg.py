import argparse
from pathlib import Path
from pyvis.network import Network
from rdflib import Graph, Literal

def build_interactive_graph(schema_path: str, data_path: str, output_html: str) -> None:
    g = Graph()
    g.parse(schema_path, format="turtle")
    g.parse(data_path, format="turtle")

    net = Network(
        height="800px",
        width="100%",
        directed=True,
        bgcolor="#0d1117",
        font_color="#f0f6fc",
    )
    net.barnes_hut(gravity=-6000, central_gravity=0.35, spring_length=220, spring_strength=0.04)

    def short_name(uri) -> str:
        text = str(uri)
        if "#" in text:
            return text.split("#")[-1]
        return text.split("/")[-1]

    # Служебные элементы схемы, которые не нужно рисовать как узлы данных
    schema_noise = {
        "Ontology", "Class", "ObjectProperty", "DatatypeProperty",
        "CropCultivar", "AgroecologicalZone", "ManagementPractice", "Pathogen",
        "recommendedForZone", "resistantTo", "susceptibleTo",
        "minAnnualPrecipitationMM", "growingDegreeDaysRequired",
        "meanAnnualPrecipitationMM", "isVerifiedByNASEC", "agro"
    }

    ignore_predicates = {"type", "label", "comment", "versionInfo", "domain", "range", "subClassOf"}

    node_types = {}
    labels = {}
    for s, p, o in g:
        p_name = short_name(p)
        if p_name == "type":
            node_types[str(s)] = short_name(o)
        elif p_name == "label":
            labels[str(s)] = str(o)

    color_map = {
        "CropCultivar": "#2ea043",        # Ярко-зеленый (Сорт / Генотип)
        "AgroecologicalZone": "#1f6feb",  # Ярко-синий (Агроклиматическая зона)
        "Pathogen": "#d29922",            # Янтарный (Патоген / Болезнь)
    }

    added_nodes = set()

    for s, p, o in g:
        pred_name = short_name(p)
        s_name = short_name(s)
        if pred_name in ignore_predicates or s_name in schema_noise:
            continue

        s_id = str(s)
        s_label = labels.get(s_id, s_name)
        s_type = node_types.get(s_id, "Entity")

        if s_id not in added_nodes:
            net.add_node(
                s_id,
                label=s_label,
                title=f"<b>{s_label}</b><br>Category: {s_type}",
                color=color_map.get(s_type, "#8b949e"),
                size=34 if s_type == "CropCultivar" else 26,
                font={"size": 16, "face": "sans-serif"},
            )
            added_nodes.add(s_id)

        if isinstance(o, Literal):
            lit_id = f"{s_id}_{pred_name}_{o}"
            net.add_node(
                lit_id,
                label=f"{pred_name}:\n{o}",
                title=f"Biophysical Attribute: {pred_name} = {o}",
                color="#21262d",
                shape="box",
                font={"size": 13, "color": "#c9d1d9"},
            )
            net.add_edge(s_id, lit_id, color="#484f58", dashes=True)
        else:
            o_id = str(o)
            o_name = short_name(o)
            if o_name in schema_noise:
                continue
            o_label = labels.get(o_id, o_name)
            o_type = node_types.get(o_id, "Entity")

            if o_id not in added_nodes:
                net.add_node(
                    o_id,
                    label=o_label,
                    title=f"<b>{o_label}</b><br>Category: {o_type}",
                    color=color_map.get(o_type, "#8b949e"),
                    size=26,
                    font={"size": 16, "face": "sans-serif"},
                )
                added_nodes.add(o_id)

            net.add_edge(
                s_id,
                o_id,
                label=pred_name,
                color="#8b949e",
                arrows="to",
                font={"size": 12, "color": "#8b949e", "strokeWidth": 0},
            )

    Path(output_html).parent.mkdir(parents=True, exist_ok=True)
    net.save_graph(output_html)
    print(f"[INFO] Clean interactive graph generated at: {output_html}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate clean interactive HTML knowledge graph")
    parser.add_argument("--schema", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--output", default="docs/index.html")
    args = parser.parse_args()

    build_interactive_graph(args.schema, args.data, args.output)

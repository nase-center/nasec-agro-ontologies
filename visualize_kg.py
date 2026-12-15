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
    net.barnes_hut(gravity=-8000, central_gravity=0.35, spring_length=240, spring_strength=0.04)

    def clean_label(uri) -> str:
        text = str(uri)
        for prefix in ("https://nasec.kz", "https://nasec.kz", "http://w3.org#"):
            text = text.replace(prefix, "")
        if "#" in text:
            text = text.split("#")[-1]
        elif "/" in text:
            text = text.split("/")[-1]
        return text

    # Разрешаем рисовать только реальные объекты данных (экземпляры)
    allowed_instances = {
        "Cultivar_Astana_2",
        "Zone_Northern_Steppe",
        "Zone_Arid_SemiDesert",
        "Pathogen_Puccinia_graminis",
    }

    node_types = {}
    labels = {}
    for s, p, o in g:
        p_name = clean_label(p)
        if p_name == "type":
            node_types[str(s)] = clean_label(o)
        elif p_name == "label":
            labels[str(s)] = str(o)

    color_map = {
        "CropCultivar": "#2ea043",        # Зеленый (Сорт пшеницы)
        "AgroecologicalZone": "#1f6feb",  # Синий (Агроклиматическая зона)
        "Pathogen": "#d29922",            # Янтарный (Болезнь)
    }

    added_nodes = set()

    for s, p, o in g:
        s_name = clean_label(s)
        pred_name = clean_label(p)

        if s_name not in allowed_instances or pred_name in ("type", "label"):
            continue

        s_id = str(s)
        s_label = labels.get(s_id, s_name)
        s_type = node_types.get(s_id, "Entity")

        if s_id not in added_nodes:
            net.add_node(
                s_id,
                label=s_label,
                title=f"<b>{s_label}</b><br>Type: {s_type}",
                color=color_map.get(s_type, "#8b949e"),
                size=38 if s_type == "CropCultivar" else 28,
                font={"size": 17, "face": "sans-serif"},
            )
            added_nodes.add(s_id)

        if isinstance(o, Literal):
            lit_id = f"{s_id}_{pred_name}_{o}"
            net.add_node(
                lit_id,
                label=f"{pred_name}:\n{o}",
                title=f"{pred_name}: {o}",
                color="#21262d",
                shape="box",
                font={"size": 14, "color": "#c9d1d9"},
            )
            net.add_edge(s_id, lit_id, color="#484f58", dashes=True)
        else:
            o_id = str(o)
            o_name = clean_label(o)
            if o_name not in allowed_instances:
                continue

            o_label = labels.get(o_id, o_name)
            o_type = node_types.get(o_id, "Entity")

            if o_id not in added_nodes:
                net.add_node(
                    o_id,
                    label=o_label,
                    title=f"<b>{o_label}</b><br>Type: {o_type}",
                    color=color_map.get(o_type, "#8b949e"),
                    size=28,
                    font={"size": 17, "face": "sans-serif"},
                )
                added_nodes.add(o_id)

            net.add_edge(
                s_id,
                o_id,
                label=pred_name,
                color="#8b949e",
                arrows="to",
                font={"size": 13, "color": "#f0f6fc", "strokeWidth": 0},
            )

    Path(output_html).parent.mkdir(parents=True, exist_ok=True)
    net.save_graph(output_html)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--schema", required=True)
    parser.add_argument("--data", required=True)
    parser.add_argument("--output", default="docs/index.html")
    args = parser.parse_args()

    build_interactive_graph(args.schema, args.data, args.output)

import sys

from graph_adt import Graph

# Norway Map Sample Data
SAMPLE_VERTICES = [
    "Alta", "Kirkenes", "Tromsø", "Narvik", "Bodø", "Mo i Rana", "Steinkjer",
    "Trondheim", "Molde", "Ålesund", "Røros", "Førde", "Lillehammer", "Hamar",
    "Bergen", "Oslo", "Drammen", "Stavanger", "Skien", "Fredrikstad", "Kristiansand",
]

SAMPLE_EDGES = [
    ("Alta", "Kirkenes", 465), ("Alta", "Tromsø", 300),
    ("Tromsø", "Narvik", 235), ("Narvik", "Bodø", 300),
    ("Bodø", "Mo i Rana", 230), ("Mo i Rana", "Steinkjer", 355),
    ("Steinkjer", "Trondheim", 120), ("Trondheim", "Molde", 220),
    ("Trondheim", "Røros", 155), ("Trondheim", "Lillehammer", 315),
    ("Molde", "Ålesund", 85), ("Ålesund", "Førde", 210),
    ("Ålesund", "Lillehammer", 345), ("Røros", "Lillehammer", 245),
    ("Røros", "Hamar", 260), ("Førde", "Lillehammer", 340),
    ("Førde", "Bergen", 175), ("Lillehammer", "Hamar", 60),
    ("Lillehammer", "Bergen", 430), ("Lillehammer", "Drammen", 205),
    ("Lillehammer", "Oslo", 185), ("Hamar", "Oslo", 126),
    ("Bergen", "Drammen", 440), ("Bergen", "Stavanger", 210),
    ("Drammen", "Oslo", 43), ("Drammen", "Skien", 100),
    ("Drammen", "Fredrikstad", 105), ("Drammen", "Stavanger", 455),
    ("Oslo", "Fredrikstad", 90), ("Skien", "Fredrikstad", 145),
    ("Skien", "Kristiansand", 210), ("Stavanger", "Kristiansand", 235),
]


# Load Sample
def load_sample(graph):
    for name in SAMPLE_VERTICES:
        graph.add_vertex(name)
    for a, b, w in SAMPLE_EDGES:
        graph.add_edge(a, b, w)
    print(f"Sample data loaded: {len(SAMPLE_VERTICES)} vertices, {len(SAMPLE_EDGES)} edges.")


# Input Name
def input_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Name cannot be empty.")


# Input Weight
def input_weight(prompt):
    while True:
        try:
            w = float(input(prompt))
            if w > 0:
                return int(w) if w.is_integer() else w
        except ValueError:
            pass
        print("Weight must be a number greater than 0.")


# Print Box
def print_box(title, lines):
    width = max(len(title), *(len(line) for line in lines)) + 4
    print("╔" + "═" * width + "╗")
    print("║" + title.center(width) + "║")
    print("╠" + "═" * width + "╣")
    for line in lines:
        print("║  " + line.ljust(width - 2) + "║")
    print("╚" + "═" * width + "╝")


# Table Border
def table_border(widths, left, middle, end):
    return left + middle.join("─" * (w + 2) for w in widths) + end


# Table Row
def table_row(cells, widths, right):
    parts = []
    for i, (cell, w) in enumerate(zip(cells, widths)):
        text = str(cell).rjust(w) if i in right else str(cell).ljust(w)
        parts.append(f" {text} ")
    return "│" + "│".join(parts) + "│"


# Print Table
def print_table(headers, rows, right=(), footer=None):
    widths = [max(len(str(cell)) for cell in column) for column in zip(headers, *rows)]
    if footer is not None:
        widths[-1] = max(widths[-1], len(str(footer[1])))

    print(table_border(widths, "┌", "┬", "┐"))
    print(table_row(headers, widths, right))
    print(table_border(widths, "├", "┼", "┤"))
    for cells in rows:
        print(table_row(cells, widths, right))

    if footer is None:
        print(table_border(widths, "└", "┴", "┘"))
        return

    span = sum(w + 3 for w in widths[:-1]) - 1
    last = widths[-1] + 2
    label, value = footer
    print(table_border(widths[:-1], "├", "┴", "┼") + "─" * last + "┤")
    print("│" + f" {label}".ljust(span) + "│" + f" {str(value).rjust(widths[-1])} " + "│")
    print("└" + "─" * span + "┴" + "─" * last + "┘")


# Add Vertex Menu
def menu_add_vertex(graph):
    n = int(input_weight("Number of vertices to add: "))
    for i in range(n):
        name = input_name(f"Region name #{i + 1}: ")
        if graph.add_vertex(name):
            print(f"Vertex '{name}' added.")
        else:
            print(f"Vertex '{name}' already exists.")


# Add Edge Menu
def menu_add_edge(graph):
    n = int(input_weight("Number of edges to add: "))
    for i in range(n):
        print(f"Edge #{i + 1}")
        a = input_name("  Vertex 1: ")
        b = input_name("  Vertex 2: ")
        w = input_weight("  Weight  : ")
        status = graph.add_edge(a, b, w)
        print("  Edge added." if status == "OK" else "  Failed: " + status)


# Delete Vertex Menu
def menu_delete_vertex(graph):
    name = input_name("Vertex to delete: ")
    if graph.delete_vertex(name):
        print(f"Vertex '{name}' and its edges deleted.")
    else:
        print("Vertex not found.")


# Delete Edge Menu
def menu_delete_edge(graph):
    a = input_name("Vertex 1: ")
    b = input_name("Vertex 2: ")
    if graph.delete_edge(a, b):
        print("Edge deleted.")
    else:
        print("Edge not found.")


# Show Graph Menu
def menu_show_graph(graph):
    data = graph.adjacency()
    if not data:
        print("Graph is empty.")
        return
    rows = []
    for name, neighbors in data:
        items = [f"{n}({w})" for n, w in neighbors] or ["-"]
        for i in range(0, len(items), 3):
            rows.append((name if i == 0 else "", ", ".join(items[i:i + 3])))
    print_table(("Vertex", "Neighbors (weight)"), rows)


# Shortest Route Menu
def menu_shortest_path(graph):
    if graph.count_vertex() < 5:
        print("The graph must have at least 5 vertices.")
        return
    start = input_name("Origin vertex     : ")
    end = input_name("Destination vertex: ")
    if graph.find_vertex(start) is None or graph.find_vertex(end) is None:
        print("Origin/destination vertex not found.")
        return

    route, total = graph.shortest_path(start, end)
    if route is None:
        print("No path connects the two vertices.")
        return

    print("\nRoute: " + " → ".join(name for name, _ in route))
    rows = [(i, route[i - 1][0], route[i][0], route[i][1]) for i in range(1, len(route))]
    print_table(("No", "From", "To", "Distance"), rows, right=(0, 3), footer=("Total distance", total))


# Main Program
def main():
    sys.stdout.reconfigure(encoding="utf-8")
    graph = Graph()
    menu = {
        "1": ("Add vertex", menu_add_vertex),
        "2": ("Add edge", menu_add_edge),
        "3": ("Delete vertex", menu_delete_vertex),
        "4": ("Delete edge", menu_delete_edge),
        "5": ("Show graph", menu_show_graph),
        "6": ("Find shortest route", menu_shortest_path),
        "7": ("Load sample data (Norway map)", load_sample),
    }

    while True:
        print()
        print_box("SHORTEST ROUTE FINDER", [f"{key}. {label}" for key, (label, _) in menu.items()] + ["0. Exit"])
        choice = input("Select menu: ").strip()

        if choice == "0":
            print("Program finished.")
            break
        if choice in menu:
            menu[choice][1](graph)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

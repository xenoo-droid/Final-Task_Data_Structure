from graph_adt import Graph

# Data Contoh Peta Norwegia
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
    print(f"Data contoh dimuat: {len(SAMPLE_VERTICES)} vertex, {len(SAMPLE_EDGES)} edge.")


# Input Nama
def input_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Nama tidak boleh kosong.")


# Input Bobot
def input_weight(prompt):
    while True:
        try:
            w = float(input(prompt))
            if w > 0:
                return int(w) if w.is_integer() else w
        except ValueError:
            pass
        print("Bobot harus angka lebih dari 0.")


# Menu Tambah Vertex
def menu_add_vertex(graph):
    n = int(input_weight("Jumlah vertex yang akan ditambah: "))
    for i in range(n):
        name = input_name(f"Nama daerah ke-{i + 1}: ")
        if graph.add_vertex(name):
            print(f"Vertex '{name}' ditambahkan.")
        else:
            print(f"Vertex '{name}' sudah ada.")


# Menu Tambah Edge
def menu_add_edge(graph):
    n = int(input_weight("Jumlah edge yang akan ditambah: "))
    for i in range(n):
        print(f"Edge ke-{i + 1}")
        a = input_name("  Vertex 1: ")
        b = input_name("  Vertex 2: ")
        w = input_weight("  Bobot   : ")
        status = graph.add_edge(a, b, w)
        print("  Edge ditambahkan." if status == "OK" else "  Gagal: " + status)


# Menu Hapus Vertex
def menu_delete_vertex(graph):
    name = input_name("Nama vertex yang dihapus: ")
    if graph.delete_vertex(name):
        print(f"Vertex '{name}' dan edge-nya dihapus.")
    else:
        print("Vertex tidak ditemukan.")


# Menu Hapus Edge
def menu_delete_edge(graph):
    a = input_name("Vertex 1: ")
    b = input_name("Vertex 2: ")
    if graph.delete_edge(a, b):
        print("Edge dihapus.")
    else:
        print("Edge tidak ditemukan.")


# Menu Rute Terpendek
def menu_shortest_path(graph):
    if graph.count_vertex() < 5:
        print("Graph minimal harus punya 5 vertex.")
        return
    start = input_name("Vertex asal  : ")
    end = input_name("Vertex tujuan: ")
    if graph.find_vertex(start) is None or graph.find_vertex(end) is None:
        print("Vertex asal/tujuan tidak ditemukan.")
        return

    route, total = graph.shortest_path(start, end)
    if route is None:
        print("Tidak ada jalur yang menghubungkan kedua vertex.")
        return

    print("\n=== RUTE TERPENDEK ===")
    print(" -> ".join(name for name, _ in route))
    print("\nJarak antar vertex:")
    for i in range(1, len(route)):
        print(f"  {route[i - 1][0]} -> {route[i][0]} : {route[i][1]}")
    print(f"\nTotal jarak: {total}")


# Main Program
def main():
    graph = Graph()
    menu = {
        "1": ("Tambah vertex", menu_add_vertex),
        "2": ("Tambah edge", menu_add_edge),
        "3": ("Hapus vertex", menu_delete_vertex),
        "4": ("Hapus edge", menu_delete_edge),
        "5": ("Tampilkan graph", lambda g: g.show()),
        "6": ("Cari rute terpendek", menu_shortest_path),
        "7": ("Muat data contoh (peta Norwegia)", load_sample),
    }

    while True:
        print("\n===== GRAPH RUTE TERPENDEK =====")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("0. Keluar")
        choice = input("Pilih menu: ").strip()

        if choice == "0":
            print("Program selesai.")
            break
        if choice in menu:
            menu[choice][1](graph)
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()

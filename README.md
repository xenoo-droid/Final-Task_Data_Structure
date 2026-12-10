<div align="center">

# 🗺️ Final-Task_Data_Structure

### Shortest Route Finder on a Weighted Graph Built with Multi Linked Lists

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-CLI-4D4D4D?logo=windowsterminal&logoColor=white)
![Data Structure](https://img.shields.io/badge/Data%20Structure-Multi%20Linked%20List-orange)
![Algorithm](https://img.shields.io/badge/Algorithm-Greedy%20Shortest%20Path-green)
![Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen)

A command-line app that finds the shortest route between two regions on a weighted, undirected graph.<br>
The graph, stack, and route search are built from scratch on top of linked lists.

</div>

---

## 📑 Table of Contents

- [📖 Overview](#-overview)
- [🌟 Highlights](#-highlights)
- [🧰 Tech Stack](#-tech-stack)
- [✨ Features](#-features)
- [📁 Project Structure](#-project-structure)
- [🚀 How to Run](#-how-to-run)
- [🧭 Menu Overview](#-menu-overview)
- [📝 Manual Input Guide](#-manual-input-guide)
- [🧱 Data Structure Design](#-data-structure-design)
- [🧠 Algorithm: Greedy Shortest Path](#-algorithm-greedy-shortest-path)
- [📈 Complexity Analysis](#-complexity-analysis)
- [🧪 Example Run](#-example-run)
- [📊 Sample Data](#-sample-data)
- [📚 References](#-references)

---

## 📖 Overview

This is the final project for the **Data Structures** course at Telkom University Surabaya. The brief:

- 🔗 Build a weighted graph with at least five vertices, using a **linked list** structure.
- ➕ Let the user enter vertices, edges, and weights **dynamically**, with free-form region names.
- 🧭 Take an origin and a destination, then find the shortest route with a **greedy shortest path** algorithm.
- 🖥️ Print the route, the distance of each segment, and the total distance in the **CLI**.

The app ships with a sample map of Norway: **21 cities** connected by **32 roads**, weighted by distance in km.

![Norway Map](src/norway_map_graph.png)

---

## 🌟 Highlights

- 🔗 **Graph from scratch.** Vertices and edges live in a hand-written multi linked list (adjacency list). No `dict` or matrix is used for the graph.
- 🧠 **Greedy shortest path (Dijkstra).** A min-heap priority queue always expands the closest unvisited vertex.
- 📚 **Stack-based route rebuild.** The route is traced back through `prev` pointers, pushed onto a stack, and popped in origin-to-destination order.
- 🛠️ **Full graph editing.** Add or delete vertices and edges at runtime. Deleting a vertex also removes every edge pointing to it.
- 🛡️ **Input validation.** Empty names, duplicates, self-loops, non-positive weights, unknown vertices, and unreachable destinations are all handled.
- 🖥️ **Clean terminal tables.** The menu, the graph, and the route are drawn as box-drawing tables with plain f-strings. Column widths adjust to the longest name.
- 📦 **Zero dependencies.** Runs on plain Python with only `heapq` and `sys` from the standard library.
- ✅ **Cross-checked results.** During development, the output was compared against NetworkX's Dijkstra for all 420 ordered origin–destination pairs in the sample map, with zero mismatches.

---

## 🧰 Tech Stack

| Category | Details |
|---|---|
| 🐍 Language | Python 3.8+ |
| 🔗 Data structures | Multi linked list (adjacency list), stack, priority queue (`heapq`) |
| 🧠 Algorithm | Greedy shortest path (Dijkstra) |
| 💻 Interface | Command Line Interface (CLI) |
| 🗃️ Version control | Git & GitHub |
| 📝 Documentation | Markdown, Mermaid diagrams |

---

## ✨ Features

- ➕ Add vertices (any region name) and weighted edges dynamically.
- 🗑️ Delete a vertex together with all of its edges, or delete a single edge.
- 👀 Display the whole graph as an adjacency list.
- 🧭 Find the shortest route from an origin to a destination. The output shows:
  - 📍 the vertices along the route,
  - 📏 the distance between each pair of consecutive vertices,
  - 🏁 the total distance.
- 📦 Load the Norway sample map for a quick demo.

---

## 📁 Project Structure

```
Final-Task_Data_Structure/
├── 📄 README.md
├── 🐍 graph_adt.py        # ADT: Edge, Vertex, Stack, PriorityQueue, Graph
├── 🐍 main.py             # CLI menu, table output, and sample data
└── 📂 src/
    └── 🖼️ norway_map_graph.png
```

---

## 🚀 How to Run

### 1️⃣ Check Python

Open a terminal and check that Python 3.8 or newer is installed:

```bash
python --version
```

- 🪟 On Windows, if `python` is not recognized, try `py --version`.
- 🍎 On macOS or Linux, use `python3 --version`.
- 📥 No Python yet? Download it from [python.org](https://www.python.org/downloads/). On Windows, tick **Add python.exe to PATH** during install.

No extra packages are needed.

### 2️⃣ Get the code

**Option A: Git**

```bash
git clone https://github.com/xenoo-droid/Final-Task_Data_Structure.git
cd Final-Task_Data_Structure
```

**Option B: ZIP**

1. On the GitHub page, click **Code** → **Download ZIP**.
2. Extract the ZIP.
3. Open the extracted folder `Final-Task_Data_Structure-main`.

### 3️⃣ Open a terminal in the project folder

| Where | How |
|---|---|
| 🪟 Windows File Explorer | Open the project folder, click the address bar, type `cmd`, then press Enter. On Windows 11 you can also right-click inside the folder → **Open in Terminal**. |
| 🍎 macOS / 🐧 Linux | `cd` into the project folder. |
| 💻 VS Code | **File** → **Open Folder**, pick the project folder, then **Terminal** → **New Terminal**. |

### 4️⃣ Run the program

| OS | Command |
|---|---|
| 🪟 Windows | `python main.py` (or `py main.py`) |
| 🍎 macOS / 🐧 Linux | `python3 main.py` |

In VS Code you can also open `main.py` and click **▶ Run Python File** at the top right. This button needs the Python extension.

> [!NOTE]
> Keep `graph_adt.py` and `main.py` in the same folder. `main.py` imports the `Graph` class from `graph_adt.py`.

### 5️⃣ Quick test

Type these inputs one by one, pressing Enter after each:

| Input | What happens |
|---|---|
| `7` | Loads the Norway sample map: `Sample data loaded: 21 vertices, 32 edges.` |
| `6` | Opens the shortest route menu |
| `Bergen` | Origin vertex |
| `Hamar` | Destination vertex. The table should end with `Total distance` 490. |
| `0` | Exits the program |

To build your own graph instead, follow the [📝 Manual Input Guide](#-manual-input-guide).

### 🔧 Troubleshooting

| Problem | Fix |
|---|---|
| `'python' is not recognized ...` or the Microsoft Store opens | Run `py main.py`, or reinstall Python with **Add python.exe to PATH** ticked. |
| `can't open file ... main.py': [Errno 2] No such file or directory` | The terminal is in the wrong folder. `cd` into the folder that contains `main.py`. |
| `ModuleNotFoundError: No module named 'graph_adt'` | `graph_adt.py` is missing next to `main.py`. Put both files in the same folder. |
| `SyntaxError` right at the start | Python is too old. Check `python --version` and use Python 3.8 or newer (`python3` on macOS/Linux). |
| Table lines look broken | Use Windows Terminal, PowerShell, or the VS Code terminal. Their fonts include box-drawing characters. |

---

## 🧭 Menu Overview

```
╔════════════════════════════════════╗
║       SHORTEST ROUTE FINDER        ║
╠════════════════════════════════════╣
║  1. Add vertex                     ║
║  2. Add edge                       ║
║  3. Delete vertex                  ║
║  4. Delete edge                    ║
║  5. Show graph                     ║
║  6. Find shortest route            ║
║  7. Load sample data (Norway map)  ║
║  0. Exit                           ║
╚════════════════════════════════════╝
```

| Menu | | Description |
|:---:|:---:|---|
| `1` | ➕ | Enter how many vertices to add, then each region name. Duplicate names are rejected. |
| `2` | 🔗 | Enter how many edges to add, then for each edge: vertex 1, vertex 2, and weight. Edges are created in both directions. |
| `3` | 🗑️ | Delete a vertex and every edge connected to it. |
| `4` | ✂️ | Delete an edge in both directions. |
| `5` | 👀 | Show a table of each vertex with its neighbors and weights. |
| `6` | 🧭 | Enter an origin and a destination. The graph needs at least 5 vertices. |
| `7` | 📦 | Load the 21 vertices and 32 edges of the Norway map. |
| `0` | 🚪 | Exit the program. |

> [!TIP]
> **Input rules**
> - Vertex names are case-insensitive (`bergen` matches `Bergen`). Special letters such as `ø` and `å` must still be typed exactly, for example `Tromsø`.
> - Weights must be numbers greater than 0. Decimals are allowed.
> - Self-loops and duplicate edges are rejected.

---

## 📝 Manual Input Guide

This section shows how to build your own graph without the sample data. The example uses 6 places and 8 roads (weights in km):

```mermaid
graph LR
    Campus ---|4| Dorm
    Campus ---|7| Market
    Dorm ---|2| Market
    Dorm ---|9| Station
    Market ---|5| Mall
    Station ---|3| Mall
    Station ---|6| Terminal
    Mall ---|10| Terminal
```

### 1️⃣ Add vertices (menu 1)

Enter the number of vertices, then each region name. Names may contain spaces, for example `Mo i Rana`.

```
Select menu: 1
Number of vertices to add: 6
Region name #1: Campus
Vertex 'Campus' added.
Region name #2: Dorm
Vertex 'Dorm' added.
Region name #3: Market
Vertex 'Market' added.
Region name #4: Station
Vertex 'Station' added.
Region name #5: Mall
Vertex 'Mall' added.
Region name #6: Terminal
Vertex 'Terminal' added.
```

### 2️⃣ Add edges (menu 2)

Enter the number of edges. For each edge, enter the two vertices it connects and its weight.

> [!IMPORTANT]
> Enter each edge **once**. The program creates both directions automatically. Both vertices must already exist from step 1.

```
Select menu: 2
Number of edges to add: 8
Edge #1
  Vertex 1: Campus
  Vertex 2: Dorm
  Weight  : 4
  Edge added.
Edge #2
  Vertex 1: Campus
  Vertex 2: Market
  Weight  : 7
  Edge added.
...
Edge #8
  Vertex 1: Mall
  Vertex 2: Terminal
  Weight  : 10
  Edge added.
```

Full edge list for this example:

| Edge # | Vertex 1 | Vertex 2 | Weight |
|:---:|---|---|:---:|
| 1 | Campus | Dorm | 4 |
| 2 | Campus | Market | 7 |
| 3 | Dorm | Market | 2 |
| 4 | Dorm | Station | 9 |
| 5 | Market | Mall | 5 |
| 6 | Station | Mall | 3 |
| 7 | Station | Terminal | 6 |
| 8 | Mall | Terminal | 10 |

### 3️⃣ Check the graph (menu 5)

Make sure every vertex and edge is correct before searching.

```
Select menu: 5
┌──────────┬─────────────────────────────────────┐
│ Vertex   │ Neighbors (weight)                  │
├──────────┼─────────────────────────────────────┤
│ Campus   │ Market(7), Dorm(4)                  │
│ Dorm     │ Station(9), Market(2), Campus(4)    │
│ Market   │ Mall(5), Dorm(2), Campus(7)         │
│ Station  │ Terminal(6), Mall(3), Dorm(9)       │
│ Mall     │ Terminal(10), Station(3), Market(5) │
│ Terminal │ Mall(10), Station(6)                │
└──────────┴─────────────────────────────────────┘
```

A vertex with more than three neighbors continues on the next line, with the Vertex cell left blank.

### 4️⃣ Find the shortest route (menu 6)

Enter the origin and destination. Letter case does not matter.

```
Select menu: 6
Origin vertex     : campus
Destination vertex: terminal

Route: Campus → Dorm → Station → Terminal
┌────┬─────────┬──────────┬──────────┐
│ No │ From    │ To       │ Distance │
├────┼─────────┼──────────┼──────────┤
│  1 │ Campus  │ Dorm     │        4 │
│  2 │ Dorm    │ Station  │        9 │
│  3 │ Station │ Terminal │        6 │
├────┴─────────┴──────────┼──────────┤
│ Total distance          │       19 │
└─────────────────────────┴──────────┘
```

The output answers the three things the brief asks for: the `Route` line lists the vertices passed, each table row is the distance between two consecutive vertices, and the last row is the total distance.

### 5️⃣ (Optional) Edit the graph and search again

Menus 1 to 4 can change the graph at any time. Here, the Dorm – Station road is deleted, so the shortest route now goes through Market and Mall.

```
Select menu: 4
Vertex 1: Dorm
Vertex 2: Station
Edge deleted.

Select menu: 6
Origin vertex     : Campus
Destination vertex: Terminal

Route: Campus → Dorm → Market → Mall → Station → Terminal
┌────┬─────────┬──────────┬──────────┐
│ No │ From    │ To       │ Distance │
├────┼─────────┼──────────┼──────────┤
│  1 │ Campus  │ Dorm     │        4 │
│  2 │ Dorm    │ Market   │        2 │
│  3 │ Market  │ Mall     │        5 │
│  4 │ Mall    │ Station  │        3 │
│  5 │ Station │ Terminal │        6 │
├────┴─────────┴──────────┼──────────┤
│ Total distance          │       20 │
└─────────────────────────┴──────────┘
```

> [!WARNING]
> Menu 3 (delete vertex) also deletes every edge connected to that vertex. If you add the vertex back, enter its edges again through menu 2.

### 🚨 Error Messages

| Situation | Program message | ✅ What to do |
|---|---|---|
| ❌ Vertex name already exists | `Vertex 'Kos' already exists.` | Use another name. `kos` and `Kos` count as the same name. |
| ❌ Empty name | `Name cannot be empty.` | Type a name, then press Enter. |
| ❌ Edge uses an unknown vertex | `Failed: Vertex not found.` | Add the vertex first through menu 1. |
| ❌ Edge from a vertex to itself | `Failed: An edge cannot connect a vertex to itself.` | Pick two different vertices. |
| ❌ Edge already exists | `Failed: Edge already exists.` | To change its weight, delete the edge through menu 4 and add it again. |
| ❌ Weight is not a number or not above 0 | `Weight must be a number greater than 0.` | The program asks again. Enter a positive number. |
| ❌ Fewer than 5 vertices when searching | `The graph must have at least 5 vertices.` | Add vertices through menu 1. |
| ❌ Unknown origin or destination | `Origin/destination vertex not found.` | Check the names through menu 5. |
| ❌ No road connects the two vertices | `No path connects the two vertices.` | Add an edge that links both parts of the graph. |

---

## 🧱 Data Structure Design

### 🔗 Multi Linked List

The graph is stored as a multi linked list (adjacency list):

- 📋 **Vertex list**: a singly linked list. `Graph.first` points to the first vertex, and each `Vertex` points to the next one through `next`.
- 🔗 **Edge lists**: each `Vertex` owns its own singly linked list of edges, starting at `first_edge`. Each `Edge` stores the target vertex, the weight, and `next`.

```
Graph.first
   │
   ▼
[Bergen] ──first_edge──► (Stavanger,210) ► (Drammen,440) ► (Lillehammer,430) ► (Førde,175)
   │ next
   ▼
[Oslo]   ──first_edge──► (Fredrikstad,90) ► (Drammen,43) ► (Hamar,126) ► (Lillehammer,185)
   │ next
   ▼
  ...
```

> [!NOTE]
> New edges are inserted at the head of the list (insert first), so neighbors are displayed in reverse input order.

### 🧩 Data Types

| Class | Attributes | Role |
|---|---|---|
| 🔗 `Edge` | `vertex`, `weight`, `next` | Node of an edge list |
| 📍 `Vertex` | `name`, `first_edge`, `next`, `dist`, `prev`, `visited` | Node of the vertex list. `dist`, `prev`, and `visited` are used by the route search. |
| 📚 `Stack` | `items` | Rebuilds the route in origin-to-destination order |
| 🎯 `PriorityQueue` | `queue`, `index` | Returns the vertex with the smallest tentative distance (`heapq`-based) |
| 🗺️ `Graph` | `first` | Graph ADT and all of its operations |

### 🔧 `Graph` Operations

| Method | Description |
|---|---|
| `find_vertex(name)` | 🔍 Find a vertex by name |
| `add_vertex(name)` | ➕ Append a vertex to the vertex list |
| `delete_vertex(name)` | 🗑️ Delete a vertex and every connected edge |
| `find_edge(v_from, v_to)` | 🔍 Find the edge from one vertex to another |
| `add_edge(name1, name2, weight)` | 🔗 Add an undirected edge (both directions) |
| `delete_edge(name1, name2)` | ✂️ Delete an edge in both directions |
| `count_vertex()` | 🔢 Count the vertices |
| `show()` | 👀 Print the graph as plain text |
| `adjacency()` | 📋 Return the graph as a list of `(vertex, [(neighbor, weight), ...])`, read from the linked lists. Used by menu 5. |
| `shortest_path(start_name, end_name)` | 🧭 Return the shortest route and its total distance |

---

## 🧠 Algorithm: Greedy Shortest Path

1. 🔄 Set `dist` of every vertex to infinity, then set `dist` of the origin to 0.
2. 📥 Put the origin into the priority queue.
3. 🎯 Take the vertex with the smallest `dist` from the priority queue. This is the **greedy choice**.
4. 🔁 For each unvisited neighbor, compute the distance through the current vertex. If it is shorter, update `dist` and `prev`, then put the neighbor into the priority queue.
5. ⏭️ Repeat steps 3 and 4 until the destination is taken or the priority queue is empty.
6. 📚 Follow `prev` from the destination back to the origin, pushing each vertex onto a stack. Pop the stack to get the route from origin to destination.

```mermaid
flowchart TD
    A([Start]) --> B["Set dist of all vertices = ∞<br/>dist of origin = 0"]
    B --> C[Enqueue origin into the priority queue]
    C --> D{Priority queue empty?}
    D -- Yes --> X([No path])
    D -- No --> E[Dequeue vertex u with the smallest dist]
    E --> F{u already visited?}
    F -- Yes --> D
    F -- No --> G[Mark u as visited]
    G --> H{u = destination?}
    H -- Yes --> I[Follow prev from destination, push onto stack]
    I --> J[Pop stack to get the route order]
    J --> K([Print route and total distance])
    H -- No --> L["Relax neighbors of u:<br/>if the new dist is shorter,<br/>update dist and prev, then enqueue"]
    L --> D
```

> [!NOTE]
> **Why the greedy choice works:** all weights are positive (the program enforces weight > 0). Once a vertex leaves the priority queue, no later path can reach it with a shorter distance. A naive greedy that always takes the cheapest next edge does not have this guarantee. From Bergen, the cheapest edge leads to Førde (175), yet the shortest route to Hamar goes through Lillehammer.

---

## 📈 Complexity Analysis

`V` = number of vertices, `E` = number of edges, `deg(v)` = number of edges at vertex `v`.

### Graph operations

| Operation | Time | Why |
|---|:---:|---|
| `find_vertex` | `O(V)` | Linear walk through the vertex list |
| `add_vertex` | `O(V)` | Duplicate check, then a walk to the tail |
| `delete_vertex` | `O(V + E)` | Every edge list is scanned to remove edges pointing to the vertex |
| `find_edge` | `O(deg(v))` | Walk through one edge list |
| `add_edge` | `O(V + deg(v))` | Two vertex lookups and a duplicate check. The insert itself is `O(1)` (insert first). |
| `delete_edge` | `O(V + deg(u) + deg(v))` | Two vertex lookups, then removal from both edge lists |
| `count_vertex` | `O(V)` | Walk through the vertex list |
| `show` / `adjacency` | `O(V + E)` | Visit every vertex and every edge |

### Helper structures

| Operation | Time |
|---|:---:|
| `Stack.push` / `Stack.pop` | `O(1)` amortized |
| `PriorityQueue.enqueue` / `dequeue` | `O(log n)` |

### Shortest path

| Phase | Time |
|---|:---:|
| Lookups and reset | `O(V)` |
| Main loop (binary heap with lazy deletion) | `O((V + E) log V)` |
| Route rebuild with the stack | `O(V)` |
| **Total** | **`O((V + E) log V)`** |

Each vertex is expanded once, so each stored edge node is relaxed at most once. The heap therefore receives at most `2E + 1` entries, which is `O(E)`. Since `log E ≤ 2 log V`, the bound simplifies to `O((V + E) log V)`.

### Space

| Structure | Space |
|---|:---:|
| Graph (vertex list + edge lists) | `O(V + E)`. Each undirected edge is stored as 2 edge nodes. |
| Priority queue | `O(E)` |
| Stack | `O(V)` |

### Adjacency list vs adjacency matrix

| | Adjacency list (this project) | Adjacency matrix |
|---|:---:|:---:|
| Space | `O(V + E)` | `O(V²)` |
| Visit all neighbors of `v` | `O(deg(v))` | `O(V)` |
| Check whether an edge exists | `O(deg(v))` | `O(1)` |
| Norway sample (21 vertices, 32 edges) | 21 vertex nodes + 64 edge nodes | 441 cells |

Road maps are sparse, so the adjacency list uses less memory, and the shortest path search only visits edges that actually exist.

---

## 🧪 Example Run

Input: menu `7`, then menu `6` with origin `Bergen` and destination `Hamar`.

```
Select menu: 7
Sample data loaded: 21 vertices, 32 edges.

Select menu: 6
Origin vertex     : Bergen
Destination vertex: Hamar

Route: Bergen → Lillehammer → Hamar
┌────┬─────────────┬─────────────┬──────────┐
│ No │ From        │ To          │ Distance │
├────┼─────────────┼─────────────┼──────────┤
│  1 │ Bergen      │ Lillehammer │      430 │
│  2 │ Lillehammer │ Hamar       │       60 │
├────┴─────────────┴─────────────┼──────────┤
│ Total distance                 │      490 │
└────────────────────────────────┴──────────┘
```

### 🔍 Search Trace

| Step | Vertex taken (dist) | `dist` updates |
|:---:|---|---|
| 1 | Bergen (0) | Førde 175, Stavanger 210, Lillehammer 430, Drammen 440 |
| 2 | Førde (175) | Ålesund 385 |
| 3 | Stavanger (210) | Kristiansand 445 |
| 4 | Ålesund (385) | Molde 470 |
| 5 | Lillehammer (430) | Hamar 490, Oslo 615, Røros 675, Trondheim 745 |
| 6 | Drammen (440) | 🔄 Oslo 615 → 483, Skien 540, Fredrikstad 545 |
| 7 | Kristiansand (445) | No change |
| 8 | Molde (470) | 🔄 Trondheim 745 → 690 |
| 9 | Oslo (483) | No change. The Oslo → Hamar path (609) is longer than 490. |
| 10 | 🏁 Hamar (490) | ✅ Destination reached, search stops |

📚 Route rebuild with the stack:

```
push: Hamar, Lillehammer, Bergen
pop : Bergen      -> distance 0
pop : Lillehammer -> distance 430
pop : Hamar       -> distance 60
```

---

## 📊 Sample Data

<details>
<summary>🇳🇴 Click to show the 32 edges of the Norway map</summary>

<br>

| Edge | Weight | Edge | Weight |
|---|:---:|---|:---:|
| Alta - Kirkenes | 465 | Røros - Hamar | 260 |
| Alta - Tromsø | 300 | Førde - Lillehammer | 340 |
| Tromsø - Narvik | 235 | Førde - Bergen | 175 |
| Narvik - Bodø | 300 | Lillehammer - Hamar | 60 |
| Bodø - Mo i Rana | 230 | Lillehammer - Bergen | 430 |
| Mo i Rana - Steinkjer | 355 | Lillehammer - Drammen | 205 |
| Steinkjer - Trondheim | 120 | Lillehammer - Oslo | 185 |
| Trondheim - Molde | 220 | Hamar - Oslo | 126 |
| Trondheim - Røros | 155 | Bergen - Drammen | 440 |
| Trondheim - Lillehammer | 315 | Bergen - Stavanger | 210 |
| Molde - Ålesund | 85 | Drammen - Oslo | 43 |
| Ålesund - Førde | 210 | Drammen - Skien | 100 |
| Ålesund - Lillehammer | 345 | Drammen - Fredrikstad | 105 |
| Røros - Lillehammer | 245 | Drammen - Stavanger | 455 |
| Oslo - Fredrikstad | 90 | Skien - Fredrikstad | 145 |
| Skien - Kristiansand | 210 | Stavanger - Kristiansand | 235 |

</details>

---

## 📚 References

- 📘 Course material: [rfirmn/python-data-structure](https://github.com/rfirmn/python-data-structure), modules on Stack, Queue, Multi Linked List, and Graph.

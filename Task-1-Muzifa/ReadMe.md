# Project 1: The To-Do List Engine

[cite_start]Welcome to the **To-Do List Engine**, developed as part of the DecodeLabs Junior Python Developer Industrial Training track[cite: 1, 2, 5]. [cite_start]This repository contains the core logic phase milestone designed to master primitive in-memory data structures, the Input-Process-Output (IPO) model, and foundational backend engineering concepts[cite: 5, 6, 47].

---

## 🚀 Architecture & Engineering Concepts

[cite_start]Rather than focusing on complex algorithms, this engine serves as a foundation for data management and state tracking[cite: 6]. [cite_start]It models the architectural patterns used by large-scale production databases[cite: 6, 37]:

* [cite_start]**The IPO Model (Input-Process-Output):** The engine orchestrates standard user data entry (**Input**), modifies state variables via business logic (**Process**), and generates structural console read-views (**Output**)[cite: 47].
* [cite_start]**Volatile In-Memory Storage:** Tasks are initialized as a dynamic array pointer on the **Stack**, with data values allocated dynamically in the **Heap**[cite: 61, 81, 83, 92].
* [cite_start]**Relational Mapping Schema:** Every task string input is mapped into a structured Python Dictionary (comprising an `id` and a `task` key) to simulate a standard SQL table row database write operation (`INSERT INTO`)[cite: 110].
* [cite_start]**Algorithmic Efficiency:** Data inserts to the end of the collection run at amortized $O(1)$ time complexity by utilizing pre-allocated heap memory[cite: 72, 73].
* [cite_start]**The Iterator Protocol:** Console display views are generated utilizing Pythonic `enumerate()` data streams to extract key/index structures dynamically[cite: 99, 102].

---

## 🛠️ Features

* **Interactive Command Line Interface (CLI):** Seamless loop to navigate backend operations securely.
* [cite_start]**Simulated Primary Keys:** Automated incrementation of task IDs to guarantee uniquely identifiable records[cite: 110].
* **Data Validation:** Integrated guards to prevent empty or null string payloads from corrupting the state list.
* [cite_start]**Structured Table View:** Clean rendering of memory contents tracking exact indexes and entry details[cite: 28, 110].

---

## 📂 File Structure

```text
├── main.py          # Complete application logic container (Engine Entry point)
└── README.md        # Technical project documentation and guidelines
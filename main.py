
"""
main.py
Modern Dark GUI - PT 101 Disk Scheduling Simulator
Algorithms: FCFS, SSTF, SCAN
"""

import tkinter as tk
from tkinter import ttk, messagebox

from algorithms import (
    simulate_fcfs,
    simulate_sstf,
    simulate_scan,
    validate_inputs
)


class DiskSchedulingApp:

    COLORS = {
        "bsu_red": "#0F172A",
        "bsu_red_dark": "#1E293B",
        "bsu_gold": "#38BDF8",

        "bg": "#0B1120",
        "card": "#1E293B",
        "card_light": "#263449",
        "border": "#334155",

        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "secondary": "#CBD5E1",

        "input_bg": "#0F172A",
        "input_fg": "#F8FAFC",

        "FCFS": "#818CF8",
        "SSTF": "#38BDF8",
        "SCAN": "#2DD4BF",

        "success": "#22C55E",
        "success_bg": "#14532D",
        "button": "#2563EB",
        "button_hover": "#1D4ED8"
    }

    def __init__(self, root):

        self.root = root

        self.root.title(
            "PT 101 - Disk Scheduling Simulator"
        )

        self.root.geometry("1240x780")
        self.root.minsize(1060, 680)

        self.root.configure(
            bg=self.COLORS["bg"]
        )

        self.sim_data = None
        self.anim_after_id = None

        self._configure_styles()
        self._build_layout()
        self._draw_empty_state()

    # ==========================================
    # STYLES
    # ==========================================

    def _configure_styles(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TCombobox",
            padding=7,
            font=("Segoe UI", 9),
            fieldbackground=self.COLORS["input_bg"],
            background=self.COLORS["card_light"],
            foreground=self.COLORS["text"],
            arrowcolor=self.COLORS["text"]
        )

        style.map(
            "TCombobox",
            fieldbackground=[
                ("readonly", self.COLORS["input_bg"])
            ],
            foreground=[
                ("readonly", self.COLORS["text"])
            ],
            selectbackground=[
                ("readonly", self.COLORS["input_bg"])
            ],
            selectforeground=[
                ("readonly", self.COLORS["text"])
            ]
        )

        style.configure(
            "TEntry",
            padding=7,
            font=("Segoe UI", 9),
            fieldbackground=self.COLORS["input_bg"],
            foreground=self.COLORS["text"]
        )

        style.configure(
            "TNotebook",
            background=self.COLORS["card"],
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            background=self.COLORS["bg"],
            foreground=self.COLORS["muted"],
            padding=[14, 8],
            font=("Segoe UI", 9, "bold")
        )

        style.map(
            "TNotebook.Tab",
            background=[
                ("selected", self.COLORS["button"])
            ],
            foreground=[
                ("selected", "#FFFFFF")
            ]
        )

        style.configure(
            "Treeview",
            background=self.COLORS["card"],
            foreground=self.COLORS["text"],
            rowheight=30,
            fieldbackground=self.COLORS["card"],
            font=("Segoe UI", 9),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background=self.COLORS["card_light"],
            foreground=self.COLORS["text"],
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padding=7
        )

        style.map(
            "Treeview",
            background=[
                ("selected", "#2563EB")
            ],
            foreground=[
                ("selected", "#FFFFFF")
            ]
        )

        style.configure(
            "Vertical.TScrollbar",
            background=self.COLORS["card_light"],
            troughcolor=self.COLORS["bg"],
            arrowcolor=self.COLORS["text"]
        )

    # ==========================================
    # MAIN LAYOUT
    # ==========================================

    def _build_layout(self):

        # HEADER

        header = tk.Frame(
            self.root,
            bg=self.COLORS["bsu_red"],
            padx=22,
            pady=14
        )

        header.pack(fill=tk.X)

        title_row = tk.Frame(
            header,
            bg=self.COLORS["bsu_red"]
        )

        title_row.pack(fill=tk.X)

        tk.Label(
            title_row,
            text="PT 101: Disk Scheduling Algorithm Simulator",
            font=("Segoe UI", 15, "bold"),
            fg="#FFFFFF",
            bg=self.COLORS["bsu_red"]
        ).pack(side=tk.LEFT)

        tk.Label(
            title_row,
            text="FCFS  •  SSTF  •  SCAN",
            font=("Segoe UI", 9, "bold"),
            fg="#38BDF8",
            bg=self.COLORS["bsu_red"],
            padx=10
        ).pack(side=tk.LEFT, padx=12)

        tk.Label(
            title_row,
            text="TOPIC 4 | GROUP 5",
            font=("Segoe UI", 8, "bold"),
            fg="#FFFFFF",
            bg="#1E3A8A",
            padx=12,
            pady=5
        ).pack(side=tk.RIGHT)

        # BLUE ACCENT LINE

        tk.Frame(
            self.root,
            bg=self.COLORS["bsu_gold"],
            height=3
        ).pack(fill=tk.X)

        # BODY

        body = tk.Frame(
            self.root,
            bg=self.COLORS["bg"],
            padx=16,
            pady=14
        )

        body.pack(fill=tk.BOTH, expand=True)

        # ======================================
        # LEFT SIDEBAR
        # ======================================

        sidebar = tk.Frame(
            body,
            bg=self.COLORS["card"],
            highlightbackground=self.COLORS["border"],
            highlightthickness=1,
            padx=16,
            pady=14,
            width=330
        )

        sidebar.pack(
            side=tk.LEFT,
            fill=tk.Y,
            padx=(0, 14)
        )

        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="Simulation Controls",
            font=("Segoe UI", 12, "bold"),
            fg=self.COLORS["text"],
            bg=self.COLORS["card"]
        ).pack(anchor="w")

        tk.Label(
            sidebar,
            text="Configure your disk scheduling inputs",
            font=("Segoe UI", 8),
            fg=self.COLORS["muted"],
            bg=self.COLORS["card"]
        ).pack(anchor="w", pady=(3, 10))

        tk.Frame(
            sidebar,
            bg=self.COLORS["border"],
            height=1
        ).pack(fill=tk.X, pady=(0, 12))

        self.mode_var = tk.StringVar(value="ALL")
        self.min_var = tk.StringVar(value="")
        self.max_var = tk.StringVar(value="")
        self.head_var = tk.StringVar(value="")
        self.dir_var = tk.StringVar(value="LEFT")
        self.queue_var = tk.StringVar(value="")

        # ALGORITHM

        self._add_label(
            sidebar,
            "1. Select Algorithm / Display Mode:"
        )

        ttk.Combobox(
            sidebar,
            textvariable=self.mode_var,
            values=["ALL", "FCFS", "SSTF", "SCAN"],
            state="readonly"
        ).pack(fill=tk.X, pady=(0, 10))

        # DISK RANGE

        row1 = tk.Frame(
            sidebar,
            bg=self.COLORS["card"]
        )

        row1.pack(fill=tk.X, pady=(0, 10))

        col_min = tk.Frame(
            row1,
            bg=self.COLORS["card"]
        )

        col_min.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=(0, 5)
        )

        self._add_label(
            col_min,
            "2. Disk Min:"
        )

        ttk.Entry(
            col_min,
            textvariable=self.min_var
        ).pack(fill=tk.X)

        col_max = tk.Frame(
            row1,
            bg=self.COLORS["card"]
        )

        col_max.pack(
            side=tk.RIGHT,
            fill=tk.X,
            expand=True,
            padx=(5, 0)
        )

        self._add_label(
            col_max,
            "3. Disk Max:"
        )

        ttk.Entry(
            col_max,
            textvariable=self.max_var
        ).pack(fill=tk.X)

        # HEAD POSITION AND DIRECTION

        row2 = tk.Frame(
            sidebar,
            bg=self.COLORS["card"]
        )

        row2.pack(fill=tk.X, pady=(0, 10))

        col_head = tk.Frame(
            row2,
            bg=self.COLORS["card"]
        )

        col_head.pack(
            side=tk.LEFT,
            fill=tk.X,
            expand=True,
            padx=(0, 5)
        )

        self._add_label(
            col_head,
            "4. Initial Head:"
        )

        ttk.Entry(
            col_head,
            textvariable=self.head_var
        ).pack(fill=tk.X)

        col_dir = tk.Frame(
            row2,
            bg=self.COLORS["card"]
        )

        col_dir.pack(
            side=tk.RIGHT,
            fill=tk.X,
            expand=True,
            padx=(5, 0)
        )

        self._add_label(
            col_dir,
            "5. SCAN Direction:"
        )

        ttk.Combobox(
            col_dir,
            textvariable=self.dir_var,
            values=["LEFT", "RIGHT"],
            state="readonly"
        ).pack(fill=tk.X)

        # REQUEST QUEUE

        self._add_label(
            sidebar,
            "6. Request Queue:"
        )

        tk.Label(
            sidebar,
            text="Separate requests using commas or spaces",
            font=("Segoe UI", 8),
            fg=self.COLORS["muted"],
            bg=self.COLORS["card"]
        ).pack(anchor="w", pady=(0, 4))

        ttk.Entry(
            sidebar,
            textvariable=self.queue_var
        ).pack(fill=tk.X, pady=(0, 13))

        # RUN BUTTON

        self._make_button(
            sidebar,
            "▶  RUN SIMULATION",
            self.run_simulation,
            self.COLORS["button"],
            "#FFFFFF",
            pady=10
        ).pack(fill=tk.X, pady=(0, 8))

        # RESET BUTTON

        self._make_button(
            sidebar,
            "↻  CLEAR / RESET ALL",
            self.clear_inputs,
            self.COLORS["card_light"],
            self.COLORS["text"],
            pady=8
        ).pack(fill=tk.X, pady=(0, 14))

        # QUICK TEST CASES

        self._add_label(
            sidebar,
            "Quick Fill Test Cases"
        )

        preset_grid = tk.Frame(
            sidebar,
            bg=self.COLORS["card"]
        )

        preset_grid.pack(fill=tk.X)

        presets = [
            ("Test 1 - Left", lambda: self.fill_preset(1)),
            ("Test 2 - Right", lambda: self.fill_preset(2)),
            ("Test 3 - Duplicates", lambda: self.fill_preset(3))
        ]

        for text, cmd in presets:

            self._make_button(
                preset_grid,
                text,
                cmd,
                self.COLORS["card_light"],
                self.COLORS["secondary"],
                pady=6
            ).pack(fill=tk.X, pady=2)

        # FORMULA BOX

        formula_box = tk.Frame(
            sidebar,
            bg="#172554",
            padx=11,
            pady=10,
            highlightbackground="#1D4ED8",
            highlightthickness=1
        )

        formula_box.pack(
            fill=tk.X,
            side=tk.BOTTOM,
            pady=(10, 0)
        )

        tk.Label(
            formula_box,
            text="ALGORITHM RULES & FORMULAS",
            font=("Segoe UI", 8, "bold"),
            fg="#38BDF8",
            bg="#172554"
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            formula_box,
            text=(
                "• FCFS: Arrival queue order\n"
                "• SSTF: Nearest cylinder next\n"
                "• SCAN: Sweeps to disk boundary\n"
                "  before reversing direction\n\n"
                "Movement = |Next - Current|"
            ),
            justify=tk.LEFT,
            font=("Segoe UI", 8),
            bg="#172554",
            fg="#DBEAFE"
        ).pack(anchor="w")

        # ======================================
        # RIGHT DASHBOARD
        # ======================================

        right_area = tk.Frame(
            body,
            bg=self.COLORS["bg"]
        )

        right_area.pack(
            side=tk.RIGHT,
            fill=tk.BOTH,
            expand=True
        )

        # ======================================
        # KPI CARDS
        # ======================================

        kpi_row = tk.Frame(
            right_area,
            bg=self.COLORS["bg"]
        )

        kpi_row.pack(
            fill=tk.X,
            pady=(0, 12)
        )

        self.kpi_widgets = {}

        for idx, (key, title) in enumerate([
            ("FCFS", "FCFS TOTAL MOVEMENT"),
            ("SSTF", "SSTF TOTAL MOVEMENT"),
            ("SCAN", "SCAN MOVEMENT")
        ]):

            card = tk.Frame(
                kpi_row,
                bg=self.COLORS["card"],
                highlightbackground=self.COLORS["border"],
                highlightthickness=1,
                padx=10,
                pady=11
            )

            card.pack(
                side=tk.LEFT,
                fill=tk.X,
                expand=True,
                padx=(0 if idx == 0 else 6, 0)
            )

            stripe = tk.Frame(
                card,
                bg=self.COLORS[key],
                width=4
            )

            stripe.pack(
                side=tk.LEFT,
                fill=tk.Y,
                padx=(0, 9)
            )

            content = tk.Frame(
                card,
                bg=self.COLORS["card"]
            )

            content.pack(
                side=tk.LEFT,
                fill=tk.BOTH,
                expand=True
            )

            top_line = tk.Frame(
                content,
                bg=self.COLORS["card"]
            )

            top_line.pack(fill=tk.X)

            tk.Label(
                top_line,
                text=title,
                font=("Segoe UI", 7, "bold"),
                fg=self.COLORS["muted"],
                bg=self.COLORS["card"]
            ).pack(side=tk.LEFT)

            badge = tk.Label(
                top_line,
                text="BEST",
                font=("Segoe UI", 7, "bold"),
                fg="#86EFAC",
                bg=self.COLORS["success_bg"],
                padx=5,
                pady=2
            )

            val_lbl = tk.Label(
                content,
                text="Waiting...",
                font=("Segoe UI", 14, "bold"),
                fg=self.COLORS["muted"],
                bg=self.COLORS["card"]
            )

            val_lbl.pack(
                anchor="w",
                pady=(5, 1)
            )

            avg_lbl = tk.Label(
                content,
                text="Avg Seek: —",
                font=("Segoe UI", 8),
                fg=self.COLORS["muted"],
                bg=self.COLORS["card"]
            )

            avg_lbl.pack(anchor="w")

            self.kpi_widgets[key] = {
                "val": val_lbl,
                "avg": avg_lbl,
                "badge": badge
            }

        # ======================================
        # GRAPH CARD
        # ======================================

        graph_card = tk.Frame(
            right_area,
            bg=self.COLORS["card"],
            highlightbackground=self.COLORS["border"],
            highlightthickness=1,
            padx=12,
            pady=10
        )

        graph_card.pack(
            fill=tk.X,
            pady=(0, 12)
        )

        graph_header = tk.Frame(
            graph_card,
            bg=self.COLORS["card"]
        )

        graph_header.pack(
            fill=tk.X,
            pady=(0, 8)
        )

        tk.Label(
            graph_header,
            text="Head Movement Seek Trajectory",
            font=("Segoe UI", 10, "bold"),
            fg=self.COLORS["text"],
            bg=self.COLORS["card"]
        ).pack(side=tk.LEFT)

        self._make_button(
            graph_header,
            "▶ Replay Animation",
            self.animate_graph,
            self.COLORS["card_light"],
            self.COLORS["text"],
            pady=4,
            padx=9
        ).pack(side=tk.RIGHT)

        legend_frame = tk.Frame(
            graph_header,
            bg=self.COLORS["card"]
        )

        legend_frame.pack(
            side=tk.RIGHT,
            padx=10
        )

        for key in ["FCFS", "SSTF", "SCAN"]:

            tk.Label(
                legend_frame,
                text=f"● {key}",
                font=("Segoe UI", 8, "bold"),
                fg=self.COLORS[key],
                bg=self.COLORS["card"]
            ).pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(
            graph_card,
            height=235,
            bg=self.COLORS["bg"],
            highlightthickness=1,
            highlightbackground=self.COLORS["border"]
        )

        self.canvas.pack(fill=tk.X)

        self.canvas.bind(
            "<Configure>",
            lambda e: self.draw_chart(1.0)
            if self.sim_data else self._draw_empty_state()
        )

        # ======================================
        # TABLE CARD
        # ======================================

        table_card = tk.Frame(
            right_area,
            bg=self.COLORS["card"],
            highlightbackground=self.COLORS["border"],
            highlightthickness=1,
            padx=10,
            pady=10
        )

        table_card.pack(
            fill=tk.BOTH,
            expand=True
        )

        self.notebook = ttk.Notebook(table_card)

        self.notebook.pack(
            fill=tk.BOTH,
            expand=True
        )

        self.trees = {}
        self.seq_labels = {}

        tabs_config = [
            (
                "COMPARE",
                "Comparison",
                ("Algorithm", "Service Sequence", "Total Movement", "Average Seek")
            ),
            (
                "FCFS",
                "FCFS Steps",
                ("Step", "From", "To", "Calculation", "Movement", "Cumulative", "Type")
            ),
            (
                "SSTF",
                "SSTF Steps",
                ("Step", "From", "To", "Calculation", "Movement", "Cumulative", "Type")
            ),
            (
                "SCAN",
                "SCAN Steps",
                ("Step", "From", "To", "Calculation", "Movement", "Cumulative", "Type")
            )
        ]

        for key, tab_title, cols in tabs_config:

            tab_frame = tk.Frame(
                self.notebook,
                bg=self.COLORS["card"],
                padx=5,
                pady=7
            )

            self.notebook.add(
                tab_frame,
                text=tab_title
            )

            seq_lbl = tk.Label(
                tab_frame,
                text="Enter simulation parameters and click RUN SIMULATION.",
                font=("Segoe UI", 8),
                bg=self.COLORS["card_light"],
                fg=self.COLORS["secondary"],
                anchor="w",
                padx=10,
                pady=8
            )

            seq_lbl.pack(
                fill=tk.X,
                pady=(0, 7)
            )

            self.seq_labels[key] = seq_lbl

            tree_wrap = tk.Frame(
                tab_frame,
                bg=self.COLORS["card"]
            )

            tree_wrap.pack(
                fill=tk.BOTH,
                expand=True
            )

            tree = ttk.Treeview(
                tree_wrap,
                columns=cols,
                show="headings"
            )

            for c in cols:

                tree.heading(c, text=c)

                width = (
                    320 if c == "Service Sequence"
                    else 210 if c == "Algorithm"
                    else 110
                )

                tree.column(
                    c,
                    width=width,
                    anchor=(
                        "w" if c in (
                            "Algorithm",
                            "Service Sequence",
                            "Type"
                        ) else "center"
                    )
                )

            vsb = ttk.Scrollbar(
                tree_wrap,
                orient="vertical",
                command=tree.yview
            )

            tree.configure(
                yscrollcommand=vsb.set
            )

            vsb.pack(
                side=tk.RIGHT,
                fill=tk.Y
            )

            tree.pack(
                side=tk.LEFT,
                fill=tk.BOTH,
                expand=True
            )

            self.trees[key] = tree

    # ==========================================
    # HELPER FUNCTIONS
    # ==========================================

    def _add_label(self, parent, text):

        tk.Label(
            parent,
            text=text,
            font=("Segoe UI", 9, "bold"),
            fg=self.COLORS["secondary"],
            bg=parent.cget("bg")
        ).pack(
            anchor="w",
            pady=(0, 4)
        )

    def _make_button(
        self,
        parent,
        text,
        command,
        bg,
        fg,
        pady=7,
        padx=8
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=self.COLORS["button_hover"],
            activeforeground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT,
            bd=0,
            pady=pady,
            padx=padx,
            cursor="hand2"
        )

    # ==========================================
    # EMPTY GRAPH
    # ==========================================

    def _draw_empty_state(self):

        self.canvas.delete("all")

        w = max(self.canvas.winfo_width(), 600)
        h = max(self.canvas.winfo_height(), 235)

        self.canvas.create_text(
            w // 2,
            h // 2,
            text=(
                "NO SIMULATION DATA YET\n\n"
                "Enter your disk parameters on the left\n"
                "and click RUN SIMULATION."
            ),
            font=("Segoe UI", 10),
            fill=self.COLORS["muted"],
            justify=tk.CENTER
        )

    # ==========================================
    # PRESET TEST CASES
    # ==========================================

    def fill_preset(self, num):

        self.mode_var.set("ALL")

        self.min_var.set("0")
        self.max_var.set("199")

        if num == 1:

            self.head_var.set("53")
            self.dir_var.set("LEFT")

            self.queue_var.set(
                "98, 183, 37, 122, 14, 124, 65, 67"
            )

        elif num == 2:

            self.head_var.set("50")
            self.dir_var.set("RIGHT")

            self.queue_var.set(
                "82, 170, 43, 140, 24, 16, 190"
            )

        elif num == 3:

            self.head_var.set("100")
            self.dir_var.set("LEFT")

            self.queue_var.set(
                "100, 25, 175, 25"
            )

    # ==========================================
    # CLEAR INPUTS
    # ==========================================

    def clear_inputs(self):

        if self.anim_after_id:

            self.root.after_cancel(
                self.anim_after_id
            )

            self.anim_after_id = None

        self.sim_data = None

        self.min_var.set("")
        self.max_var.set("")
        self.head_var.set("")
        self.queue_var.set("")

        self.mode_var.set("ALL")
        self.dir_var.set("LEFT")

        self._draw_empty_state()

        for key in self.kpi_widgets:

            self.kpi_widgets[key]["val"].config(
                text="Waiting...",
                font=("Segoe UI", 13, "bold"),
                fg=self.COLORS["muted"]
            )

            self.kpi_widgets[key]["avg"].config(
                text="Avg Seek: —"
            )

            self.kpi_widgets[key]["badge"].pack_forget()

        for key, tree in self.trees.items():

            tree.delete(
                *tree.get_children()
            )

            self.seq_labels[key].config(
                text="Enter simulation parameters and click RUN SIMULATION.",
                fg=self.COLORS["secondary"]
            )

    # ==========================================
    # RUN SIMULATION
    # ==========================================

    def run_simulation(self):

        try:

            head, reqs, d_min, d_max, direction = validate_inputs(
                self.head_var.get(),
                self.queue_var.get(),
                self.min_var.get(),
                self.max_var.get(),
                self.dir_var.get()
            )

        except ValueError as err:

            messagebox.showerror(
                "Input Validation Error",
                str(err)
            )

            return

        if self.anim_after_id:

            self.root.after_cancel(
                self.anim_after_id
            )

            self.anim_after_id = None

        results = {

            "FCFS": simulate_fcfs(
                head,
                reqs
            ),

            "SSTF": simulate_sstf(
                head,
                reqs
            ),

            "SCAN": simulate_scan(
                head,
                reqs,
                d_min,
                d_max,
                direction
            )
        }

        self.sim_data = {

            "head": head,
            "reqs": reqs,
            "d_min": d_min,
            "d_max": d_max,
            "direction": direction,
            "mode": self.mode_var.get(),
            "results": results

        }

        self._update_kpis()
        self._update_tables()
        self.animate_graph()

    # ==========================================
    # UPDATE KPI CARDS
    # ==========================================

    def _update_kpis(self):

        results = self.sim_data["results"]

        best_total = min(
            r["total"] for r in results.values()
        )

        for key in ["FCFS", "SSTF", "SCAN"]:

            r = results[key]
            w = self.kpi_widgets[key]

            w["val"].config(
                text=f"{r['total']} cylinders",
                font=("Segoe UI", 14, "bold"),
                fg=self.COLORS[key]
            )

            w["avg"].config(
                text=f"Avg Seek: {r['avg']:.2f} cyl/req"
            )

            if r["total"] == best_total:

                w["badge"].pack(side=tk.RIGHT)

            else:

                w["badge"].pack_forget()

    # ==========================================
    # UPDATE TABLES
    # ==========================================

    def _update_tables(self):

        d = self.sim_data
        results = d["results"]

        best_total = min(
            r["total"] for r in results.values()
        )

        winners = [
            k for k, r in results.items()
            if r["total"] == best_total
        ]

        self.seq_labels["COMPARE"].config(
            text=(
                f"Range [{d['d_min']} - {d['d_max']}]  |  "
                f"Head: {d['head']}  |  "
                f"SCAN: {d['direction']}  |  "
                f"Best: {', '.join(winners)} ({best_total} cylinders)"
            ),
            fg=self.COLORS["text"]
        )

        # COMPARISON TABLE

        comp_tree = self.trees["COMPARE"]

        comp_tree.delete(
            *comp_tree.get_children()
        )

        for key in ["FCFS", "SSTF", "SCAN"]:

            r = results[key]

            tag = (
                " [BEST]"
                if r["total"] == best_total
                else ""
            )

            comp_tree.insert(
                "",
                tk.END,
                values=(
                    r["name"] + tag,
                    " -> ".join(
                        map(str, r["sequence"])
                    ),
                    f"{r['total']} cylinders",
                    f"{r['avg']:.2f} cyl/req"
                )
            )

        # ALGORITHM STEP TABLES

        for key in ["FCFS", "SSTF", "SCAN"]:

            r = results[key]

            self.seq_labels[key].config(
                text=(
                    "Service Sequence: "
                    + " -> ".join(
                        map(str, r["sequence"])
                    )
                ),
                fg=self.COLORS[key]
            )

            tree = self.trees[key]

            tree.delete(
                *tree.get_children()
            )

            for idx, s in enumerate(
                r["steps"],
                start=1
            ):

                tree.insert(
                    "",
                    tk.END,
                    values=(
                        idx,
                        s["from"],
                        s["to"],
                        f"|{s['to']} - {s['from']}|",
                        s["movement"],
                        s["cumulative"],
                        s["note"]
                    )
                )

    # ==========================================
    # GRAPH ANIMATION
    # ==========================================

    def animate_graph(self):

        if not self.sim_data:

            messagebox.showinfo(
                "No Simulation Data",
                "Please enter inputs and click RUN SIMULATION first."
            )

            return

        if self.anim_after_id:

            self.root.after_cancel(
                self.anim_after_id
            )

            self.anim_after_id = None

        steps_count = 35
        current_frame = 0

        def tick():

            nonlocal current_frame

            current_frame += 1

            progress = min(
                current_frame / steps_count,
                1.0
            )

            self.draw_chart(progress)

            if progress < 1.0:

                self.anim_after_id = self.root.after(
                    28,
                    tick
                )

            else:

                self.anim_after_id = None

        tick()

    # ==========================================
    # DRAW GRAPH
    # ==========================================

    def draw_chart(self, progress=1.0):

        self.canvas.delete("all")

        if not self.sim_data:
            self._draw_empty_state()
            return

        d_min = self.sim_data["d_min"]
        d_max = self.sim_data["d_max"]
        results = self.sim_data["results"]
        mode = self.sim_data["mode"]

        keys = (
            ["FCFS", "SSTF", "SCAN"]
            if mode == "ALL"
            else [mode]
        )

        w = max(self.canvas.winfo_width(), 600)
        h = max(self.canvas.winfo_height(), 235)

        # One separate panel per algorithm, placed left to right.
        # Inside each panel: time (service order) runs left -> right,
        # cylinder number runs bottom (min) -> top (max).
        margin = 10
        gap = 12
        n = len(keys)
        panel_w = (w - 2 * margin - gap * (n - 1)) / n

        pad_l = 34
        pad_r = 14
        pad_t = 34
        pad_b = 22
        plot_h = h - pad_t - pad_b

        max_steps = max(len(results[k]["sequence"]) for k in keys)
        label_font = ("Consolas", 8, "bold") if n == 1 else ("Consolas", 7, "bold")

        for i, k in enumerate(keys):

            r = results[k]
            seq = r["sequence"]
            color = self.COLORS[k]

            x0 = margin + i * (panel_w + gap)
            plot_x0 = x0 + pad_l
            plot_w = panel_w - pad_l - pad_r
            plot_y0 = pad_t
            plot_y1 = pad_t + plot_h

            # PANEL FRAME + TITLE

            self.canvas.create_rectangle(
                x0, 4, x0 + panel_w, h - 4,
                outline=self.COLORS["border"]
            )

            self.canvas.create_text(
                x0 + panel_w / 2,
                16,
                text=f"{k}  -  {r['total']} cylinders",
                font=("Segoe UI", 9, "bold"),
                fill=color
            )

            # CYLINDER AXIS (vertical, left side of each panel)

            self.canvas.create_line(
                plot_x0, plot_y0, plot_x0, plot_y1,
                fill="#64748B",
                width=1.5
            )

            def cyl_to_y(c):
                return plot_y1 - (
                    (c - d_min) / (d_max - d_min)
                ) * (plot_y1 - plot_y0)

            for tick_value in [d_min, (d_min + d_max) // 2, d_max]:

                y = cyl_to_y(tick_value)

                self.canvas.create_line(
                    plot_x0 - 4, y, plot_x0 + 4, y,
                    fill="#94A3B8"
                )

                self.canvas.create_text(
                    plot_x0 - 7, y,
                    text=str(tick_value),
                    anchor="e",
                    font=("Segoe UI", 8, "bold"),
                    fill="#CBD5E1"
                )

                self.canvas.create_line(
                    plot_x0 + 4, y, plot_x0 + plot_w, y,
                    fill="#334155",
                    dash=(3, 3)
                )

            if max_steps <= 1:
                continue

            # POINTS (x = step order, y = cylinder)

            pts = [
                (
                    plot_x0 + 8 + (
                        idx / (max_steps - 1)
                    ) * (plot_w - 16),
                    cyl_to_y(cyl),
                    cyl
                )
                for idx, cyl in enumerate(seq)
            ]

            total_segs = len(pts) - 1
            exact = progress * total_segs
            full_segs = int(exact)
            frac = exact - full_segs

            for j in range(min(full_segs, total_segs)):

                self.canvas.create_line(
                    pts[j][0], pts[j][1],
                    pts[j + 1][0], pts[j + 1][1],
                    fill=color,
                    width=2.5
                )

            if full_segs < total_segs and frac > 0:

                x1, y1, _ = pts[full_segs]
                x2, y2, _ = pts[full_segs + 1]

                self.canvas.create_line(
                    x1, y1,
                    x1 + (x2 - x1) * frac,
                    y1 + (y2 - y1) * frac,
                    fill=color,
                    width=2.5
                )

            for idx, (x, y, cyl) in enumerate(pts):

                if idx <= int(exact + 0.999):

                    self.canvas.create_oval(
                        x - 4, y - 4, x + 4, y + 4,
                        fill=color,
                        outline="#0F172A",
                        width=1
                    )

                    # label above the dot, or below if too close to the top
                    label_y = y - 11 if y - plot_y0 > 14 else y + 11

                    self.canvas.create_text(
                        x, label_y,
                        text=str(cyl),
                        font=label_font,
                        fill="#F8FAFC"
                    )


# ==============================================
# START APPLICATION
# ==============================================

if __name__ == "__main__":

    root = tk.Tk()

    app = DiskSchedulingApp(root)

    root.mainloop()

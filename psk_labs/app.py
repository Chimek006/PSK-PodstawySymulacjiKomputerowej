# -*- coding: utf-8 -*-
"""Wspolne okno uruchomieniowe dla trzech laboratoriów."""

from __future__ import annotations

import tkinter as tk
from math import isfinite
from tkinter import messagebox, ttk

import numpy as np

try:
    import matplotlib

    matplotlib.use("TkAgg")
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    from matplotlib.figure import Figure
except ImportError:  # Aplikacja nadal pokazuje tabele, tylko bez wykresow.
    Figure = None
    FigureCanvasTkAgg = None

from .matrix_calculations import calculate_all, validate_probability_matrix
from .middle_square import detect_cycle, generate_middle_square_sequence
from .poisson_process import generate_poisson_process, validate_poisson_process


WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 900
FONT_FAMILY = "Segoe UI"

COLORS = {
    "background": "#f4f6f8",
    "surface": "#ffffff",
    "surface_alt": "#eef2f7",
    "border": "#d8dee9",
    "text": "#18212f",
    "muted": "#5f6b7a",
    "accent": "#2563eb",
    "accent_dark": "#1e40af",
    "green": "#0f766e",
    "amber": "#b45309",
    "red": "#b91c1c",
}


MATRIX_P = np.array(
    [
        [0.1, 0.2, 0.3],
        [0.1, 0.1, 0.2],
    ],
    dtype=float,
)
MATRIX_X_VALUES = np.array([1, 2], dtype=float)
MATRIX_Y_VALUES = np.array([3, 2, 1], dtype=float)


def format_float(value: float) -> str:
    """Formatuje liczbe tak, zeby dobrze wygladala w tabeli GUI."""
    return f"{value:.6f}".rstrip("0").rstrip(".")


def parse_positive_int(raw_value: str, field_name: str) -> int:
    """Czyta dodatnia liczbe calkowita z pola formularza."""
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{field_name}: podaj liczbe calkowita.") from exc

    if value <= 0:
        raise ValueError(f"{field_name}: wartosc musi byc dodatnia.")

    return value


def parse_positive_float(raw_value: str, field_name: str) -> float:
    """Czyta dodatnia liczbe zmiennoprzecinkowa z pola formularza."""
    try:
        value = float(raw_value.replace(",", "."))
    except ValueError as exc:
        raise ValueError(f"{field_name}: podaj liczbe.") from exc

    if not isfinite(value) or value <= 0:
        raise ValueError(f"{field_name}: wartosc musi byc dodatnia.")

    return value


def parse_nonnegative_int(raw_value: str, field_name: str) -> int:
    """Czyta nieujemna liczbe calkowita z pola formularza."""
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{field_name}: podaj liczbe calkowita.") from exc

    if value < 0:
        raise ValueError(f"{field_name}: wartosc nie moze byc ujemna.")

    return value


class LabApp:
    """Tkinterowa aplikacja scalajaca trzy male projekty."""

    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("Laboratoria PSK")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.root.maxsize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.root.configure(bg=COLORS["background"])

        self.page = tk.Frame(self.root, bg=COLORS["background"])
        self.page.pack(fill="both", expand=True)

        self._configure_style()
        self.show_home()

    def run(self) -> None:
        self.root.mainloop()

    def _configure_style(self) -> None:
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "TFrame",
            background=COLORS["background"],
        )
        style.configure(
            "Surface.TFrame",
            background=COLORS["surface"],
            bordercolor=COLORS["border"],
            relief="solid",
        )
        style.configure(
            "TLabel",
            background=COLORS["background"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 10),
        )
        style.configure(
            "Muted.TLabel",
            background=COLORS["background"],
            foreground=COLORS["muted"],
            font=(FONT_FAMILY, 10),
        )
        style.configure(
            "Title.TLabel",
            background=COLORS["background"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 22, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background=COLORS["background"],
            foreground=COLORS["muted"],
            font=(FONT_FAMILY, 11),
        )
        style.configure(
            "PanelTitle.TLabel",
            background=COLORS["surface"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 13, "bold"),
        )
        style.configure(
            "PanelText.TLabel",
            background=COLORS["surface"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 10),
        )
        style.configure(
            "PanelMuted.TLabel",
            background=COLORS["surface"],
            foreground=COLORS["muted"],
            font=(FONT_FAMILY, 10),
        )
        style.configure(
            "Primary.TButton",
            background=COLORS["accent"],
            foreground="#ffffff",
            borderwidth=0,
            focusthickness=0,
            font=(FONT_FAMILY, 11, "bold"),
            padding=(18, 12),
        )
        style.map(
            "Primary.TButton",
            background=[("active", COLORS["accent_dark"]), ("pressed", COLORS["accent_dark"])],
            foreground=[("disabled", "#d8dee9")],
        )
        style.configure(
            "Nav.TButton",
            background=COLORS["surface_alt"],
            foreground=COLORS["text"],
            borderwidth=0,
            focusthickness=0,
            font=(FONT_FAMILY, 10, "bold"),
            padding=(12, 8),
        )
        style.map(
            "Nav.TButton",
            background=[("active", COLORS["border"]), ("pressed", COLORS["border"])],
        )
        style.configure(
            "Home.TButton",
            background=COLORS["surface"],
            foreground=COLORS["text"],
            borderwidth=1,
            focusthickness=0,
            font=(FONT_FAMILY, 13, "bold"),
            padding=(20, 24),
        )
        style.map(
            "Home.TButton",
            background=[("active", COLORS["surface_alt"]), ("pressed", COLORS["surface_alt"])],
            bordercolor=[("active", COLORS["accent"])],
        )
        style.configure(
            "TEntry",
            fieldbackground="#ffffff",
            foreground=COLORS["text"],
            padding=(8, 6),
        )
        style.configure(
            "Treeview",
            background="#ffffff",
            fieldbackground="#ffffff",
            foreground=COLORS["text"],
            rowheight=24,
            font=(FONT_FAMILY, 9),
        )
        style.configure(
            "Treeview.Heading",
            background=COLORS["surface_alt"],
            foreground=COLORS["text"],
            font=(FONT_FAMILY, 9, "bold"),
        )

    def _clear_page(self) -> None:
        for child in self.page.winfo_children():
            child.destroy()
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

    def _header(self, title: str, subtitle: str, show_back: bool = True) -> tk.Frame:
        header = tk.Frame(self.page, bg=COLORS["background"])
        header.pack(fill="x", padx=28, pady=(24, 14))
        header.columnconfigure(1, weight=1)

        if show_back:
            back_button = ttk.Button(
                header,
                text="←",
                style="Nav.TButton",
                command=self.show_home,
                width=3,
            )
            back_button.grid(row=0, column=0, rowspan=2, sticky="nw", padx=(0, 16), pady=(2, 0))

        title_label = ttk.Label(header, text=title, style="Title.TLabel")
        title_label.grid(row=0, column=1, sticky="w")

        subtitle_label = ttk.Label(header, text=subtitle, style="Subtitle.TLabel")
        subtitle_label.grid(row=1, column=1, sticky="w", pady=(4, 0))

        return header

    def _body(self) -> tk.Frame:
        body = tk.Frame(self.page, bg=COLORS["background"])
        body.pack(fill="both", expand=True, padx=28, pady=(0, 28))
        return body

    def _panel(self, parent: tk.Misc, title: str | None = None) -> tk.Frame:
        outer = tk.Frame(parent, bg=COLORS["border"])
        inner = tk.Frame(outer, bg=COLORS["surface"], padx=18, pady=16)
        inner.pack(fill="both", expand=True, padx=1, pady=1)

        if title:
            ttk.Label(inner, text=title, style="PanelTitle.TLabel").pack(anchor="w", pady=(0, 12))

        return outer

    def _panel_inner(self, panel: tk.Frame) -> tk.Frame:
        return panel.winfo_children()[0]

    def _form_row(
        self,
        parent: tk.Misc,
        label: str,
        variable: tk.StringVar,
        width: int = 12,
    ) -> ttk.Entry:
        row = tk.Frame(parent, bg=COLORS["surface"])
        row.pack(fill="x", pady=(0, 10))

        ttk.Label(row, text=label, style="PanelText.TLabel", width=18).pack(side="left")
        entry = ttk.Entry(row, textvariable=variable, width=width)
        entry.pack(side="left", fill="x", expand=True)
        return entry

    def _value_grid(self, parent: tk.Misc, values: list[tuple[str, str]]) -> None:
        grid = tk.Frame(parent, bg=COLORS["surface"])
        grid.pack(fill="x")
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        for index, (label, value) in enumerate(values):
            row = index // 2
            col = index % 2
            cell = tk.Frame(grid, bg=COLORS["surface_alt"], padx=12, pady=10)
            cell.grid(row=row, column=col, sticky="ew", padx=(0 if col == 0 else 8, 8 if col == 0 else 0), pady=4)

            ttk.Label(cell, text=label, style="PanelMuted.TLabel").pack(anchor="w")
            ttk.Label(
                cell,
                text=value,
                style="PanelText.TLabel",
                font=(FONT_FAMILY, 12, "bold"),
            ).pack(anchor="w", pady=(3, 0))

    def _treeview(
        self,
        parent: tk.Misc,
        columns: tuple[str, ...],
        headings: tuple[str, ...],
        widths: tuple[int, ...],
        height: int,
    ) -> ttk.Treeview:
        frame = tk.Frame(parent, bg=COLORS["surface"])
        frame.pack(fill="both", expand=True)

        tree = ttk.Treeview(frame, columns=columns, show="headings", height=height)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        for column, heading, width in zip(columns, headings, widths):
            tree.heading(column, text=heading)
            tree.column(column, anchor="center", width=width, stretch=True)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        return tree

    def _embed_figure(self, parent: tk.Misc, figure: Figure) -> None:
        if FigureCanvasTkAgg is None:
            notice = ttk.Label(
                parent,
                text="Brak biblioteki matplotlib - wykres nie moze zostac wyswietlony.",
                style="PanelMuted.TLabel",
                wraplength=440,
            )
            notice.pack(fill="both", expand=True, padx=12, pady=12)
            return

        canvas = FigureCanvasTkAgg(figure, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def _show_error(self, message: str) -> None:
        messagebox.showerror("Niepoprawne dane", message, parent=self.root)

    def show_home(self) -> None:
        self._clear_page()
        self._header(
            "Laboratoria PSK",
            "Jedno okno, trzy zadania. Wybierz laboratorium do uruchomienia.",
            show_back=False,
        )

        body = self._body()
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=1)
        body.columnconfigure(2, weight=1)
        body.rowconfigure(0, weight=1)

        labs = [
            (
                "lab 0.9 - macierz",
                "Rozklad laczny, rozklady brzegowe, E(X), E(Y), kowariancja i korelacja.",
                self.show_matrix_lab,
            ),
            (
                "lab 1.2 - algorytm kwadratowy von Neumanna",
                "Generator metody srodkowego kwadratu z tabela wartosci i wykresami.",
                self.show_von_neumann_lab,
            ),
            (
                "lab 2.4 - poisson-process",
                "Proces Poissona z czasami miedzy zdarzeniami, tabela i wykresem.",
                self.show_poisson_lab,
            ),
        ]

        for column, (title, description, command) in enumerate(labs):
            panel = self._panel(body)
            panel.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 10, 0 if column == 2 else 10))
            inner = self._panel_inner(panel)
            inner.configure(padx=22, pady=22)

            ttk.Label(inner, text=title, style="PanelTitle.TLabel", wraplength=285).pack(anchor="w")
            ttk.Label(
                inner,
                text=description,
                style="PanelMuted.TLabel",
                wraplength=285,
            ).pack(anchor="w", pady=(10, 24))
            ttk.Button(inner, text="Otworz", style="Primary.TButton", command=command).pack(anchor="w", side="bottom")

    def show_matrix_lab(self) -> None:
        self._clear_page()
        self._header(
            "lab 0.9 - macierz",
            "Wyniki, ktore wczesniej byly w terminalu, sa teraz w oknie aplikacji.",
        )

        body = self._body()
        body.columnconfigure(0, weight=4)
        body.columnconfigure(1, weight=5)
        body.rowconfigure(0, weight=1)

        matrix_panel = self._panel(body, "Podglad macierzy P")
        matrix_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        matrix_inner = self._panel_inner(matrix_panel)

        stats_panel = self._panel(body, "Wyniki obliczen")
        stats_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        stats_inner = self._panel_inner(stats_panel)

        self._draw_matrix_preview(matrix_inner)
        self._draw_matrix_results(stats_inner)

    def _draw_matrix_preview(self, parent: tk.Misc) -> None:
        valid = validate_probability_matrix(MATRIX_P)
        status_color = COLORS["green"] if valid else COLORS["red"]
        status_text = (
            "Macierz P jest poprawnym rozkladem prawdopodobienstwa."
            if valid
            else "Macierz P nie jest poprawnym rozkladem prawdopodobienstwa."
        )

        status = tk.Label(
            parent,
            text=status_text,
            bg=COLORS["surface"],
            fg=status_color,
            font=(FONT_FAMILY, 10, "bold"),
        )
        status.pack(anchor="w", pady=(0, 18))

        table = tk.Frame(parent, bg=COLORS["surface"])
        table.pack(anchor="center", pady=(8, 18))

        header_bg = COLORS["surface_alt"]
        cell_bg = "#e0f2fe"
        sum_bg = "#ecfdf5"

        self._matrix_cell(table, "", 0, 0, header_bg, bold=True)
        for col, y_value in enumerate(MATRIX_Y_VALUES, start=1):
            self._matrix_cell(table, f"Y={format_float(y_value)}", 0, col, header_bg, bold=True)
        self._matrix_cell(table, "suma X", 0, 4, sum_bg, bold=True)

        marginal_x = np.sum(MATRIX_P, axis=1)
        marginal_y = np.sum(MATRIX_P, axis=0)

        for row, x_value in enumerate(MATRIX_X_VALUES, start=1):
            self._matrix_cell(table, f"X={format_float(x_value)}", row, 0, header_bg, bold=True)
            for col, probability in enumerate(MATRIX_P[row - 1], start=1):
                self._matrix_cell(table, format_float(probability), row, col, cell_bg)
            self._matrix_cell(table, format_float(marginal_x[row - 1]), row, 4, sum_bg, bold=True)

        self._matrix_cell(table, "suma Y", 3, 0, sum_bg, bold=True)
        for col, probability in enumerate(marginal_y, start=1):
            self._matrix_cell(table, format_float(probability), 3, col, sum_bg, bold=True)
        self._matrix_cell(table, format_float(np.sum(MATRIX_P)), 3, 4, "#dcfce7", bold=True)

        ttk.Label(
            parent,
            text="Wiersze odpowiadaja wartosciom X = 1, 2; kolumny wartosciom Y = 3, 2, 1.",
            style="PanelMuted.TLabel",
            wraplength=420,
        ).pack(anchor="w", pady=(6, 0))

    def _matrix_cell(
        self,
        parent: tk.Misc,
        text: str,
        row: int,
        column: int,
        bg: str,
        bold: bool = False,
    ) -> None:
        cell = tk.Label(
            parent,
            text=text,
            bg=bg,
            fg=COLORS["text"],
            width=10,
            height=3,
            borderwidth=1,
            relief="solid",
            font=(FONT_FAMILY, 10, "bold" if bold else "normal"),
        )
        cell.grid(row=row, column=column, padx=2, pady=2, sticky="nsew")

    def _draw_matrix_results(self, parent: tk.Misc) -> None:
        if not validate_probability_matrix(MATRIX_P):
            ttk.Label(parent, text="Nie mozna policzyc wynikow dla niepoprawnej macierzy.", style="PanelText.TLabel").pack(
                anchor="w"
            )
            return

        results = calculate_all(MATRIX_X_VALUES, MATRIX_Y_VALUES, MATRIX_P)

        self._value_grid(
            parent,
            [
                ("X(Omega)", "[1, 2]"),
                ("Y(Omega)", "[3, 2, 1]"),
                ("Rozklad brzegowy X", np.array2string(results["marginal_x"], precision=4)),
                ("Rozklad brzegowy Y", np.array2string(results["marginal_y"], precision=4)),
                ("E(X)", format_float(results["E_X"])),
                ("E(Y)", format_float(results["E_Y"])),
                ("E(XY)", format_float(results["E_XY"])),
                ("cov(X,Y)", format_float(results["cov_XY"])),
                ("var(X)", format_float(results["var_X"])),
                ("var(Y)", format_float(results["var_Y"])),
                ("sigma_X", format_float(results["std_X"])),
                ("sigma_Y", format_float(results["std_Y"])),
                ("rho(X,Y)", format_float(results["rho"])),
                ("Niezaleznosc", "tak" if results["independent"] else "nie"),
            ],
        )

        dependency = (
            "X i Y sa liniowo zalezne, poniewaz |rho| = 1."
            if results["linearly_dependent"]
            else "X i Y nie sa liniowo zalezne, poniewaz |rho| != 1."
        )
        ttk.Label(parent, text=dependency, style="PanelMuted.TLabel", wraplength=520).pack(anchor="w", pady=(12, 0))

    def show_von_neumann_lab(self) -> None:
        self._clear_page()
        self._header(
            "lab 1.2 - algorytm kwadratowy von Neumanna",
            "Podaj ziarno i liczbe probek, a aplikacja wygeneruje ciag oraz wykresy.",
        )

        body = self._body()
        body.columnconfigure(0, weight=0)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        controls_panel = self._panel(body, "Parametry")
        controls_panel.grid(row=0, column=0, sticky="ns", padx=(0, 10))
        controls_inner = self._panel_inner(controls_panel)
        controls_inner.configure(width=260)
        controls_inner.pack_propagate(False)

        self.von_seed_var = tk.StringVar(value="1234")
        self.von_count_var = tk.StringVar(value="50")
        self._form_row(controls_inner, "Ziarno", self.von_seed_var)
        self._form_row(controls_inner, "Liczba probek", self.von_count_var)
        ttk.Button(
            controls_inner,
            text="Generuj",
            style="Primary.TButton",
            command=self.generate_von_neumann,
        ).pack(anchor="w", pady=(8, 18))

        ttk.Label(
            controls_inner,
            text=(
                "Metoda bierze srodkowe cyfry kwadratu aktualnego ziarna. "
                "Dla bardzo krotkich ziaren wyniki szybko wpadaja w cykl albo w zero."
            ),
            style="PanelMuted.TLabel",
            wraplength=220,
        ).pack(anchor="w")

        output_panel = self._panel(body)
        output_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        self.von_output = self._panel_inner(output_panel)
        self.generate_von_neumann()

    def generate_von_neumann(self) -> None:
        try:
            seed = parse_positive_int(self.von_seed_var.get(), "Ziarno")
            count = parse_positive_int(self.von_count_var.get(), "Liczba probek")
            values, seed_sequence = generate_middle_square_sequence(seed, count)
        except ValueError as exc:
            self._show_error(str(exc))
            return

        for child in self.von_output.winfo_children():
            child.destroy()

        self.von_output.columnconfigure(0, weight=1)
        self.von_output.columnconfigure(1, weight=1)
        self.von_output.rowconfigure(1, weight=1)

        summary = tk.Frame(self.von_output, bg=COLORS["surface"])
        summary.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        self._value_grid(
            summary,
            [
                ("Ziarno poczatkowe", str(seed)),
                ("Liczba wartosci", str(count)),
                ("Minimum", format_float(min(values))),
                ("Maksimum", format_float(max(values))),
            ],
        )

        table_panel = tk.Frame(self.von_output, bg=COLORS["surface"])
        table_panel.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        ttk.Label(table_panel, text="Wartosci", style="PanelTitle.TLabel").pack(anchor="w", pady=(0, 8))
        tree = self._treeview(
            table_panel,
            columns=("index", "seed", "value"),
            headings=("Nr", "Ziarno", "Wartosc"),
            widths=(50, 110, 110),
            height=14,
        )
        for index, value in enumerate(values, start=1):
            tree.insert("", "end", values=(index, seed_sequence[index], f"{value:.6f}"))

        status_panel = tk.Frame(self.von_output, bg=COLORS["surface"])
        status_panel.grid(row=2, column=0, sticky="ew", padx=(0, 8), pady=(12, 0))
        ttk.Label(status_panel, text="Status generatora", style="PanelTitle.TLabel").pack(anchor="w", pady=(0, 8))
        ttk.Label(
            status_panel,
            text=self._von_status_text(seed_sequence),
            style="PanelMuted.TLabel",
            wraplength=360,
        ).pack(anchor="w")

        charts_panel = tk.Frame(self.von_output, bg=COLORS["surface"])
        charts_panel.grid(row=1, column=1, rowspan=2, sticky="nsew", padx=(8, 0))
        charts_panel.rowconfigure(0, weight=1)
        charts_panel.rowconfigure(1, weight=1)
        charts_panel.columnconfigure(0, weight=1)
        self._draw_von_charts(charts_panel, values, seed)

    def _von_status_text(self, seed_sequence: list[int]) -> str:
        parts = []

        if 0 in seed_sequence[1:]:
            parts.append(f"Generator wpadl w same zera od kroku {seed_sequence.index(0)}.")

        cycle = detect_cycle(seed_sequence)
        if cycle is None:
            parts.append("Nie wykryto cyklu w wygenerowanej sekwencji.")
        else:
            cycle_start, repeated_index, repeated_seed = cycle
            parts.append(
                "Wykryto cykl: "
                f"ziarno {repeated_seed} pojawilo sie ponownie na pozycji {repeated_index}. "
                f"Cykl zaczyna sie od pozycji {cycle_start}."
            )

        return "\n".join(parts)

    def _draw_von_charts(self, parent: tk.Misc, values: list[float], seed: int) -> None:
        if Figure is None:
            self._embed_figure(parent, None)  # type: ignore[arg-type]
            return

        sequence_frame = tk.Frame(parent, bg=COLORS["surface"])
        sequence_frame.grid(row=0, column=0, sticky="nsew", pady=(0, 8))

        histogram_frame = tk.Frame(parent, bg=COLORS["surface"])
        histogram_frame.grid(row=1, column=0, sticky="nsew", pady=(8, 0))

        indexes = list(range(1, len(values) + 1))

        sequence_figure = Figure(figsize=(5.2, 2.45), dpi=100)
        sequence_axis = sequence_figure.add_subplot(111)
        sequence_axis.plot(indexes, values, marker="o", linestyle="-", markersize=3, alpha=0.75, color=COLORS["accent"])
        sequence_axis.set_title(f"Ciag liczb, ziarno {seed}")
        sequence_axis.set_xlabel("Indeks")
        sequence_axis.set_ylabel("Wartosc")
        sequence_axis.set_ylim(0, 1)
        sequence_axis.grid(True, alpha=0.3)
        sequence_figure.tight_layout()
        self._embed_figure(sequence_frame, sequence_figure)

        histogram_figure = Figure(figsize=(5.2, 2.45), dpi=100)
        histogram_axis = histogram_figure.add_subplot(111)
        histogram_axis.hist(values, bins=10, edgecolor="#111827", color="#38bdf8", alpha=0.8)
        histogram_axis.set_title("Histogram wartosci")
        histogram_axis.set_xlabel("Wartosc")
        histogram_axis.set_ylabel("Liczba")
        histogram_axis.set_xlim(0, 1)
        histogram_axis.grid(True, axis="y", alpha=0.3)
        histogram_figure.tight_layout()
        self._embed_figure(histogram_frame, histogram_figure)

    def show_poisson_lab(self) -> None:
        self._clear_page()
        self._header(
            "lab 2.4 - poisson-process",
            "Generowanie czasow miedzy zdarzeniami i czasow zdarzen procesu Poissona.",
        )

        body = self._body()
        body.columnconfigure(0, weight=0)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        controls_panel = self._panel(body, "Parametry")
        controls_panel.grid(row=0, column=0, sticky="ns", padx=(0, 10))
        controls_inner = self._panel_inner(controls_panel)
        controls_inner.configure(width=260)
        controls_inner.pack_propagate(False)

        self.poisson_lambda_var = tk.StringVar(value="1.0")
        self.poisson_count_var = tk.StringVar(value="100")
        self.poisson_seed_var = tk.StringVar(value="42")
        self._form_row(controls_inner, "Lambda", self.poisson_lambda_var)
        self._form_row(controls_inner, "Liczba zdarzen", self.poisson_count_var)
        self._form_row(controls_inner, "Seed", self.poisson_seed_var)
        ttk.Button(
            controls_inner,
            text="Generuj",
            style="Primary.TButton",
            command=self.generate_poisson,
        ).pack(anchor="w", pady=(8, 18))

        ttk.Label(
            controls_inner,
            text=(
                "Aplikacja losuje odstepy z rozkladu wykladniczego Exp(lambda), "
                "a nastepnie sumuje je do czasow wystapienia kolejnych zdarzen."
            ),
            style="PanelMuted.TLabel",
            wraplength=220,
        ).pack(anchor="w")

        output_panel = self._panel(body)
        output_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        self.poisson_output = self._panel_inner(output_panel)
        self.generate_poisson()

    def generate_poisson(self) -> None:
        try:
            lam = parse_positive_float(self.poisson_lambda_var.get(), "Lambda")
            count = parse_positive_int(self.poisson_count_var.get(), "Liczba zdarzen")
            seed = parse_nonnegative_int(self.poisson_seed_var.get(), "Seed")
            interarrival_times, event_times = generate_poisson_process(count=count, lam=lam, seed=seed)
            validate_poisson_process(interarrival_times, event_times, expected_count=count)
        except (ValueError, AssertionError) as exc:
            self._show_error(str(exc))
            return

        for child in self.poisson_output.winfo_children():
            child.destroy()

        self.poisson_output.columnconfigure(0, weight=1)
        self.poisson_output.columnconfigure(1, weight=1)
        self.poisson_output.rowconfigure(1, weight=1)

        summary = tk.Frame(self.poisson_output, bg=COLORS["surface"])
        summary.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        self._value_grid(
            summary,
            [
                ("Lambda", format_float(lam)),
                ("Seed", str(seed)),
                ("Liczba zdarzen", str(count)),
                ("Ostatni czas", format_float(float(event_times[-1]))),
                ("Sredni odstep", format_float(float(np.mean(interarrival_times)))),
                ("Maks. odstep", format_float(float(np.max(interarrival_times)))),
            ],
        )

        chart_panel = tk.Frame(self.poisson_output, bg=COLORS["surface"])
        chart_panel.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        self._draw_poisson_chart(chart_panel, event_times, lam, seed)

        table_panel = tk.Frame(self.poisson_output, bg=COLORS["surface"])
        table_panel.grid(row=1, column=1, sticky="nsew", padx=(8, 0))
        ttk.Label(table_panel, text="Wygenerowane wartosci", style="PanelTitle.TLabel").pack(anchor="w", pady=(0, 8))
        tree = self._treeview(
            table_panel,
            columns=("number", "interarrival", "event_time"),
            headings=("Nr", "Czas miedzy", "Czas zdarzenia"),
            widths=(50, 120, 120),
            height=18,
        )
        for number, interarrival, event_time in zip(
            range(1, len(event_times) + 1),
            interarrival_times,
            event_times,
        ):
            tree.insert("", "end", values=(number, f"{interarrival:.6f}", f"{event_time:.6f}"))

    def _draw_poisson_chart(self, parent: tk.Misc, event_times: np.ndarray, lam: float, seed: int) -> None:
        if Figure is None:
            self._embed_figure(parent, None)  # type: ignore[arg-type]
            return

        event_numbers = np.arange(1, len(event_times) + 1)
        figure = Figure(figsize=(5.3, 5.2), dpi=100)
        axis = figure.add_subplot(111)
        axis.plot(event_numbers, event_times, marker="o", linewidth=1.4, markersize=3, color=COLORS["green"])
        axis.set_title(f"Proces Poissona, lambda={format_float(lam)}, seed={seed}")
        axis.set_xlabel("Numer zdarzenia")
        axis.set_ylabel("Czas zdarzenia")
        axis.grid(True, alpha=0.3)
        figure.tight_layout()
        self._embed_figure(parent, figure)


def main() -> None:
    """Uruchamia aplikacje okienkowa."""
    LabApp().run()


if __name__ == "__main__":
    main()

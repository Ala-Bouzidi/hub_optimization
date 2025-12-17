import sys
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTableWidget,
    QTableWidgetItem, QMessageBox,
    QSpinBox, QCheckBox
)
from PyQt5.QtCore import Qt
from model.hub_optimizer import solve_hub_problem
from visualization.graph_view import show_graph

class AdvancedHubUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PB15 – Choix des hubs de transport")
        self.resize(900, 600)

        # ---------- TITRE ----------
        title = QLabel("<h1>PB15 – Application 4</h1><h3>Optimisation des hubs</h3>")
        title.setAlignment(Qt.AlignCenter)

        # ---------- TABLE VILLES ----------
        self.city_table = QTableWidget(5, 2)
        self.city_table.setHorizontalHeaderLabels(["Ville", "Coût"])

        cities = [("Tunis","8"),("Sfax","6"),("Sousse","5"),("Bizerte","4"),("Gabes","3")]
        for i,(c,v) in enumerate(cities):
            self.city_table.setItem(i,0,QTableWidgetItem(c))
            self.city_table.setItem(i,1,QTableWidgetItem(v))

        city_btns = QHBoxLayout()
        add_city = QPushButton("➕ Ajouter ville")
        rem_city = QPushButton("➖ Supprimer ville")
        add_city.clicked.connect(self.add_city)
        rem_city.clicked.connect(self.remove_city)
        city_btns.addWidget(add_city)
        city_btns.addWidget(rem_city)

        # ---------- TABLE CONNEXIONS ----------
        self.edge_table = QTableWidget(4, 2)
        self.edge_table.setHorizontalHeaderLabels(["Ville 1", "Ville 2"])

        edges = [("Tunis","Sousse"),("Tunis","Bizerte"),("Sousse","Sfax"),("Sfax","Gabes")]
        for i,(a,b) in enumerate(edges):
            self.edge_table.setItem(i,0,QTableWidgetItem(a))
            self.edge_table.setItem(i,1,QTableWidgetItem(b))

        edge_btns = QHBoxLayout()
        add_edge = QPushButton("➕ Ajouter connexion")
        rem_edge = QPushButton("➖ Supprimer connexion")
        add_edge.clicked.connect(self.add_edge)
        rem_edge.clicked.connect(self.remove_edge)
        edge_btns.addWidget(add_edge)
        edge_btns.addWidget(rem_edge)

        # ---------- OPTIONS ----------
        self.max_hubs = QSpinBox()
        self.max_hubs.setRange(1,20)
        self.max_hubs.setValue(3)
        self.use_max = QCheckBox("Limiter le nombre de hubs")

        opt_layout = QHBoxLayout()
        opt_layout.addWidget(QLabel("Nombre max de hubs :"))
        opt_layout.addWidget(self.max_hubs)
        opt_layout.addWidget(self.use_max)

        # ---------- BOUTON ----------
        optimize_btn = QPushButton("Lancer l'optimisation")
        optimize_btn.setStyleSheet("font-size:16px; padding:8px")
        optimize_btn.clicked.connect(self.optimize)

        self.result = QLabel("Résultat :")

        # ---------- LAYOUT ----------
        layout = QVBoxLayout()
        layout.addWidget(title)
        layout.addWidget(QLabel("Villes"))
        layout.addWidget(self.city_table)
        layout.addLayout(city_btns)
        layout.addWidget(QLabel("Connexions"))
        layout.addWidget(self.edge_table)
        layout.addLayout(edge_btns)
        layout.addLayout(opt_layout)
        layout.addWidget(optimize_btn)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def add_city(self):
        self.city_table.insertRow(self.city_table.rowCount())

    def remove_city(self):
        r = self.city_table.currentRow()
        if r >= 0:
            self.city_table.removeRow(r)

    def add_edge(self):
        self.edge_table.insertRow(self.edge_table.rowCount())

    def remove_edge(self):
        r = self.edge_table.currentRow()
        if r >= 0:
            self.edge_table.removeRow(r)

    def optimize(self):
        try:
            cities, cost = [], {}
            for r in range(self.city_table.rowCount()):
                c = self.city_table.item(r,0)
                v = self.city_table.item(r,1)
                if c and v:
                    cities.append(c.text())
                    cost[c.text()] = float(v.text())

            edges = []
            for r in range(self.edge_table.rowCount()):
                a = self.edge_table.item(r,0)
                b = self.edge_table.item(r,1)
                if a and b:
                    edges.append((a.text(), b.text()))

            max_h = self.max_hubs.value() if self.use_max.isChecked() else None

            selected, total = solve_hub_problem(cities, cost, edges, max_h)
            self.result.setText(
                f"Hubs sélectionnés : {', '.join(selected)} | Coût total = {total}"
            )

            show_graph(cities, edges, selected)

        except Exception as e:
            QMessageBox.critical(self, "Erreur", str(e))

import gurobipy as gp
from gurobipy import GRB


def solve_hub_problem(cities, cost, edges, max_hubs=None):
    """
    Résout le problème de sélection minimale de hubs (vertex cover / dominating set)
    en garantissant la couverture correcte de toutes les villes.
    """

   
    cities = [c.strip() for c in cities]
    cost = {c.strip(): cost[c] for c in cost}

    clean_edges = []
    for i, j in edges:
        i, j = i.strip(), j.strip()
        if i != j:
            clean_edges.append((i, j))

  
    neighbors = {c: set() for c in cities}

    for i, j in clean_edges:
        if i in neighbors and j in neighbors:
            neighbors[i].add(j)
            neighbors[j].add(i)

  
    for c in cities:
        if c not in cost:
            raise ValueError(f"❌ Coût manquant pour la ville : {c}")

  
    for c in cities:
        if len(neighbors[c]) == 0:
            raise ValueError(
                f"❌ La ville '{c}' est isolée (aucune connexion). "
                "Impossible de garantir la couverture."
            )

    model = gp.Model("Hub_Selection_Correct")

    # Variable binaire : hub ou non
    x = model.addVars(cities, vtype=GRB.BINARY, name="Hub")

    # Fonction objectif : coût minimal
    model.setObjective(
        gp.quicksum(cost[c] * x[c] for c in cities),
        GRB.MINIMIZE
    )

  
    for c in cities:
        model.addConstr(
            x[c] + gp.quicksum(x[n] for n in neighbors[c]) >= 1,
            name=f"cover_{c}"
        )

   
    if max_hubs is not None:
        model.addConstr(
            gp.quicksum(x[c] for c in cities) <= max_hubs,
            name="max_hubs"
        )

   
    model.optimize()

    if model.Status != GRB.OPTIMAL:
        raise RuntimeError("❌ Aucune solution optimale trouvée.")

    selected_hubs = [c for c in cities if x[c].X > 0.5]
    total_cost = model.objVal

    return selected_hubs, total_cost

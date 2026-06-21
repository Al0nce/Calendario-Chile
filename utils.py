def ajustar_primero(g):
    """Si el primer valor es 0, lo cambia a 1."""
    g = g.copy()
    if g.iloc[0] == 0:
        g.iloc[0] = 1
    return g

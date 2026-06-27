# Pérdida típica del RM (estilo Bradley-Terry)
loss = -log_sigmoid( r_φ(x, y_winner) - r_φ(x, y_loser) )
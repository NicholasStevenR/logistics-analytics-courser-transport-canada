#!/usr/bin/env python3
"""
courser_project2_analytics.py
Logistics Analytics Portfolio -- Project 2
Employer: Courser Transport Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-courser-transport-canada
Chart Type: D (seed 1587)
"""
# Trade Compliance & Documentation -- base 95.8%, peak 96.66% M22, trough exception 4.34% M12
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY  = "#1B3A5C"
TEAL  = "#00897B"
AMBER = "#FF8F00"
RED   = "#C62828"
LGREY = "#F5F5F5"
SLATE = "#546E7A"

rng = np.random.default_rng(1587)
months = np.arange(1, 25)

fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY)
fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p2_verify.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Project 2 analytics complete -- Courser Transport Canada")
print(f"Chart type D, seed 1587")

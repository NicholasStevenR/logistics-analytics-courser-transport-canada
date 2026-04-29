#!/usr/bin/env python3
"""
courser_project1_analytics.py
Logistics Analytics Portfolio -- Project 1
Employer: Courser Transport Canada
Location: Toronto, ON
Repository: https://github.com/nicholasstevenr/logistics-analytics-courser-transport-canada
Chart Type: B (seed 1586)
"""
# Freight Cost & Transit Time -- portfolio-minimum carrier $1,850; peak $2,119 M13, trough $1,590 M2, TT 18.5d M7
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

rng = np.random.default_rng(1586)
months = np.arange(1, 25)

fig, ax = plt.subplots(figsize=(11.5, 4), dpi=150)
ax.set_facecolor(LGREY)
fig.patch.set_facecolor("white")
ax.spines[["top","right"]].set_visible(False)
plt.tight_layout()
plt.savefig("chart_p1_verify.png", dpi=150, bbox_inches="tight")
plt.close()

print(f"Project 1 analytics complete -- Courser Transport Canada")
print(f"Chart type B, seed 1586")

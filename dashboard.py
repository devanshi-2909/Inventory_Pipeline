import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

products = pd.read_csv("products.csv")
sales = pd.read_csv("sales.csv")

total_products = len(products)
total_stock = products["stock"].sum()
products["stock_value"] = products["price"] * products["stock"]
total_value = products["stock_value"].sum()
total_revenue = sales["total_amount"].sum()

category_stock = products.groupby("category")["stock"].sum()
product_revenue = sales.groupby("product")["total_amount"].sum()

BG = "#0f172a"
CARD = "#1e293b"
TEAL = "#2dd4bf"
WHITE = "#f8fafc"
GRAY = "#94a3b8"

fig = plt.figure(figsize=(14, 8), facecolor=BG)
gs = fig.add_gridspec(3, 3, height_ratios=[1, 2.2, 2.2], hspace=0.6, wspace=0.35)
fig.suptitle("Inventory Dashboard", fontsize=22, fontweight="bold", color=WHITE)

cards = [
    ("Total Products", f"{total_products}"),
    ("Total Stock", f"{total_stock}"),
    ("Stock Value", f"Rs {total_value:,.0f}"),
    ("Total Revenue", f"Rs {total_revenue:,.0f}"),
]

ax_cards = fig.add_subplot(gs[0, :])
ax_cards.axis("off")
ax_cards.set_xlim(0, 4)
ax_cards.set_ylim(0, 1)

for i, (title, value) in enumerate(cards):
    box = FancyBboxPatch((i + 0.05, 0.1), 0.9, 0.8,
                         boxstyle="round,pad=0.02,rounding_size=0.08",
                         facecolor=CARD, edgecolor=TEAL, linewidth=1.5)
    ax_cards.add_patch(box)
    ax_cards.text(i + 0.5, 0.68, title, ha="center", fontsize=12, color=GRAY)
    ax_cards.text(i + 0.5, 0.35, value, ha="center", fontsize=18,
                  fontweight="bold", color=TEAL)

ax1 = fig.add_subplot(gs[1, 0])
bars = ax1.barh(category_stock.index, category_stock.values, color=TEAL)
ax1.bar_label(bars, padding=5, color=WHITE, fontweight="bold")
ax1.set_title("Stock by Category", fontweight="bold", color=WHITE)
ax1.set_facecolor(CARD)
ax1.tick_params(colors=WHITE, length=0)

ax2 = fig.add_subplot(gs[1, 1:])
bars = ax2.bar(product_revenue.index, product_revenue.values, color=TEAL, width=0.45)
ax2.bar_label(bars, padding=5, color=WHITE, fontweight="bold")
ax2.set_title("Revenue by Product", fontweight="bold", color=WHITE)
ax2.set_facecolor(CARD)
ax2.tick_params(colors=WHITE, length=0)

ax3 = fig.add_subplot(gs[2, :])
stock_sorted = products.sort_values("stock")
bars = ax3.barh(stock_sorted["name"], stock_sorted["stock"], color=TEAL, height=0.5)
ax3.bar_label(bars, padding=5, color=WHITE, fontweight="bold")
ax3.set_title("Stock by Product", fontweight="bold", color=WHITE)
ax3.set_facecolor(CARD)
ax3.set_xlim(0, 580)
ax3.tick_params(colors=WHITE, length=0)

for ax in [ax1, ax2, ax3]:
    for spine in ax.spines.values():
        spine.set_visible(False)

plt.savefig("dashboard.png", dpi=150, facecolor=BG, bbox_inches="tight")
print("Dark dashboard saved: dashboard.png")
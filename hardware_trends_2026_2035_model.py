# hardware_trends_2026_2035_model.py
# Author: Sudipta Mondal | YuvaIntern Week 4 Capstone Quantitative Model
import math

# --- MODEL A: Global Semiconductor Market Scenarios (2026-2030, USD Trillions) ---
years_proj = [2026, 2027, 2028, 2029, 2030]
rev_bear = [1.50 * (1.065 ** k) for k in range(5)]
rev_base = [1.65, 2.05, 2.05*1.09, 2.05*(1.09**2), 2.05*(1.09**3)]
rev_bull = [1.80, 2.55, 2.55*1.105, 2.55*(1.105**2), 2.55*(1.105**3)]
print('=== MODEL A: Global Semiconductor Scenarios (USD Trillions) ===')
for y, b1, b2, b3 in zip(years_proj, rev_bear, rev_base, rev_bull):
    print(f'  {y}: Bear=${b1:.2f}T | Base=${b2:.2f}T | Bull=${b3:.2f}T')

# --- MODEL B: Wide-Bandgap Wafer Geometric DPW & Unit Cost (25 mm^2 Die) ---
A_DIE, EDGE_EXCL = 25.0, 3.0  # 5x5 mm power MOSFET die, 3 mm edge exclusion
def dpw_circular(d_mm):
    d_eff = d_mm - 2.0 * EDGE_EXCL
    r_eff = d_eff / 2.0
    return int(math.floor((math.pi * r_eff**2 / A_DIE) - (math.pi * d_eff / math.sqrt(2 * A_DIE))))
wafers = [(150.0, 0.88, 1.00), (200.0, 0.90, 1.35), (300.0, 0.91, 2.15)]
base_unit_cost = wafers[0][2] / (dpw_circular(wafers[0][0]) * wafers[0][1])
print('\n=== MODEL B: WBG Wafer Scaling Economics (150/200/300 mm) ===')
dpw_list, cost_list = [], []
for d_mm, yld, w_cost in wafers:
    dpw = dpw_circular(d_mm)
    net = int(round(dpw * yld))
    u_cost = w_cost / (dpw * yld)
    rel_pct = (u_cost / base_unit_cost) * 100.0
    dpw_list.append(dpw); cost_list.append(u_cost)
    print(f'  {int(d_mm)} mm: Gross={dpw:,d} | Net={net:,d} | Rel Cost/Good Die={rel_pct:.1f}%')
print(f'  300 vs 200 mm Multiplier: {dpw_list[2]/dpw_list[1]:.2f}x | Cost Cut: {(1-cost_list[2]/cost_list[1])*100:.1f}%')

# --- MODEL C: India ISM 2.0 Consumption & Domestic Value Capture (USD Billions) ---
ind_data = [(2024,45.0,12.0),(2026,62.0,16.0),(2028,82.0,24.0),(2030,108.0,32.0),(2032,128.0,39.0),(2035,155.0,46.0)]
print('\n=== MODEL C: India Semiconductor Demand & Domestic Capture ===')
for y, tot, pct in ind_data:
    dom = tot * pct / 100.0
    print(f'  {y}: Total=${tot:5.1f}B | Domestic={pct:4.1f}% (${dom:5.1f}B) | Import=${tot-dom:5.1f}B')

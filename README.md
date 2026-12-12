# Electronic Hardware Evaluation & Strategic Forecast (2026–2035)
**YuvaIntern Virtual Electronics & Hardware Insights Internship — Week 4 Final Capstone**  
**Author:** Sudipta Mondal | **Document Reference:** YI-EH-2026-W4-FINAL

## Overview
This repository accompanies the Week 4 Final Capstone Report evaluating historical semiconductor milestones (1947–2025), contemporary 2026 hardware inflections (2 nm GAAFET/BSPDN, HBM4, Co-Packaged Optics, 300 mm SiC/GaN, RISC-V), and a ten-year strategic forecast (2026–2035).

## Repository Contents
* **Week4_Evaluation_Future_Trends_Electronic_Hardware.docx** — Complete 34.0-hour capstone report featuring 4 high-resolution 300-DPI charts, 12 analytical tables, and 12 industry references.
* **`hardware_trends_2026_2035_model.py`** — Reproducible Python 3 script implementing the three quantitative models in Sections 5 and 7:
  1. **Model A:** Bear (`$1.93T`), Base (`$2.65T`), and Bull (`$3.44T`) global semiconductor revenue trajectories (2026–2030).
  2. **Model B:** Circular-wafer geometric Die-Per-Wafer (DPW) and unit cost scaling across 150 mm, 200 mm, and 300 mm Wide-Bandgap (SiC/GaN) wafers (`2.36×` die multiplier, `-33.2%` cost per good die).
  3. **Model C:** India Semiconductor Mission (ISM 2.0) consumption and domestic value-capture forecast (`16%` / `$9.9B` in 2026 → `32%` / `$34.6B` in 2030 → `46%` / `$71.3B` in 2035).

## How to Run the Quantitative Model
```bash
python3 hardware_trends_2026_2035_model.py
```
*(Uses only the Python standard `math` library—no external dependencies required.)*

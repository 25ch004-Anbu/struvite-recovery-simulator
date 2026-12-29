# `J-02` — Struvite ($\text{MgNH}_4\text{PO}_4 \cdot 6\text{H}_2\text{O}$) Phosphorus Recovery Speciation & Crystallizer Simulator

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Waste Recovery & Circular Economy | **Tier:** Advanced | **Priority Score:** 8.56/10 (Rank #14)  
> **Contribution Class:** `Integration + Nutrient Recovery` | **Data Provenance:** `deterministic_aqueous_equilibrium`

## Engineering Problem
Wastewater digester centrate contains high N & P that causes nuisance pipe scaling (struvite crust!) yet represents a finite mined-phosphate substitute slow-release fertilizer.

## Scope & Implementation Summary
Struvite (MgNH4PO4·6H2O) phosphorus recovery simulator solving Davies activity-corrected supersaturation index (SI) vs pH/Mg:P ratio and MSMPR crystal-size population balance.

## Mathematical Model & Governing Equations
- Supersaturation Index: $SI = \log_{10}\!\left(\frac{\gamma_{Mg^{2+}}[Mg^{2+}]\gamma_{NH_4^+}[NH_4^+]\gamma_{PO_4^{3-}}[PO_4^{3-}]}{K_{sp}}\right)$
- MSMPR steady population: $n(L) = n_0 \exp\!\left(-\frac{L}{G\tau}\right)$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/struvite-recovery-simulator.git
cd struvite-recovery-simulator
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m struvite_sim.cli --out-dir results
```

## Repository Layout
```text
struvite-recovery-simulator/
├── src/struvite_sim/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Ohlinger, K. N., Young, T. M., & Schroeder, E. D. (1998). *Water Res.*, 32(12), 3607-3614.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/struvite-recovery-simulator`.

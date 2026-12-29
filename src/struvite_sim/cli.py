from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from struvite_sim.struvite import msmpr_dominant_size_um, struvite_si


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    phs = np.linspace(6.0, 11.0, 60)
    sis = [struvite_si(float(ph)) for ph in phs]
    csd = msmpr_dominant_size_um()
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(phs, sis, lw=2, color="#0f766e")
    axes[0].axhline(0.0, color="#dc2626", ls="--", label="Saturation (SI=0)")
    axes[0].set(xlabel="pH", ylabel="Supersaturation Index (SI)", title="Struvite Precipitation Window (Davies)")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(csd["L_um"], csd["n_norm"], lw=2, color="#2563eb", label=f"L_dom={csd['L_dominant_um']:.0f} µm")
    axes[1].set(xlabel="Crystal Size L (µm)", ylabel="Normalized n(L)/n₀", title="MSMPR Crystal Population Density")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "J-02", "data_origin": "deterministic_aqueous_equilibrium", "SI_pH8_5": struvite_si(8.5), "L_dominant_um": csd["L_dominant_um"]}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# J-02 Verification Report\n\n- **Struvite SI @ pH 8.5:** {summary['SI_pH8_5']:.2f}\n- **MSMPR dominant crystal size:** {csd['L_dominant_um']:.1f} µm\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Figure 094 — 六边形分箱与条件分位线. Render one supplement from the shared atlas generator."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared"))
from render_one import render
if __name__ == "__main__":
    render(52, Path(__file__).resolve().parent / "plot.pdf")

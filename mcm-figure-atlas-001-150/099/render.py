"""Figure 099 — 双系列随机效应排名点图. Render one supplement from the shared atlas generator."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared"))
from render_one import render
if __name__ == "__main__":
    render(81, Path(__file__).resolve().parent / "plot.pdf")

"""Generate a numbered supplementary plate, preserving its original shared random stream."""
from pathlib import Path
import os, sys, subprocess, tempfile
import fitz

def render(original_index, target):
    if not 1 <= original_index <= 132:
        raise ValueError("original_index must be 1–132")
    target=Path(target).resolve()
    generator=Path(__file__).resolve().with_name("atlas_generator.py")
    with tempfile.TemporaryDirectory(prefix="mcm_atlas_") as tmp:
        env=dict(os.environ, MPLBACKEND="Agg", MPLCONFIGDIR=tmp, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
        subprocess.run([sys.executable, str(generator)],cwd=tmp,env=env,check=True)
        k=original_index-1; x=432*(k%2); y=324*(k%4//2)
        with fitz.open(Path(tmp)/"MCM_ICM_Atlas.pdf") as src:
            out=fitz.open(); p=out.new_page(width=576,height=432)
            p.show_pdf_page(p.rect,src,k//4,clip=fitz.Rect(x+1,y+1,x+431,y+323))
            out.save(target,garbage=4,deflate=True)

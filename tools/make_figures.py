#!/usr/bin/env python3
"""Regenerate every figure in figures/ and write tools/figure-check.txt.

Run from anywhere:  python3 tools/make_figures.py [name ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figlib
import fig_prop1
REGISTRY = {}
REGISTRY.update(fig_prop1.FIGS)
try:
    import fig_other
    REGISTRY.update(fig_other.FIGS)
except ImportError:
    pass

if __name__ == "__main__":
    want = sys.argv[1:] or sorted(REGISTRY)
    for name in want:
        fig = REGISTRY[name]()
        figlib.save(fig, name)
        print("wrote", name)
    figlib.write_log(os.path.join(os.path.dirname(os.path.abspath(__file__)), "figure-check.txt"))

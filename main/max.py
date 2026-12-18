"""Compatibility entry point for installations using main/max.py."""

from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).resolve().parents[1] / 'max.py'), run_name='__main__')

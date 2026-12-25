# Configuration file for the Sphinx documentation builder.

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

# -- Project information -----------------------------------------------------

project = 'lm-studio-wrapper'
copyright = '2026, FuchsCrafter'
author = 'FuchsCrafter'
release = '0.3.0'

# -- General configuration ---------------------------------------------------

extensions = ["sphinx.ext.autodoc"]

templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------

html_theme = 'basic'
html_static_path = ['_static']
html_css_files = ['custom.css']

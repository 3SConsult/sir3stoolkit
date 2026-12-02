# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.abspath('../src'))

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'sir3stoolkit'
copyright = f'2025 - {datetime.now().year} 3S Consult GmbH'
author = '3S Consult GmbH'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

autodoc_mock_imports = ["clr", "System", "Sir3S_Repository", "Sir3S_Toolkit"]

extensions = [
    # Built-in extensions
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.doctest',
    'sphinx.ext.todo',
    'sphinx.ext.coverage',
    'sphinx.ext.napoleon',
    'sphinx.ext.ifconfig',
    'sphinx.ext.viewcode',
    'sphinx.ext.extlinks',
    # Third-party extensions
    'nbsphinx',
    'sphinx_copybutton',
    'sphinx_togglebutton',
    'sphinx_codeautolink'
]

# sphinx-codeautolink: links names in code cells (incl. tutorial notebooks) to the API documentation.
# Cells of a notebook are read as one program, so e.g. s3s.OpenModel in a later cell is resolved
# from s3s = SIR3S_Model_Dataframes() in an earlier one.
codeautolink_concat_default = True
# Each function's entry in the API documentation lists the code examples (tutorials) that use it.
codeautolink_autodoc_inject = True

# generate autosummary pages
autosummary_generate = True

templates_path = ['_templates']
exclude_patterns = []

# source_suffix = ['.rst', '.md']
source_suffix = '.rst'

# The master toctree document.
master_doc = 'index'

# The name of the Pygments (syntax highlighting) style to use. 'default' has a neutral grey background
# ('sphinx' has a yellowish green one).
pygments_style = 'default'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_favicon = '_static/favicon.ico'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_js_files = ['custom.js']

# Copy buttons on code (incl. notebook input cells), not on notebook outputs.
copybutton_selector = 'div.highlight pre:not(.nboutput pre)'

# Note at the top of every tutorial notebook page.
nbsphinx_prolog = r"""
.. container:: nb-prolog

   This tutorial is a Jupyter notebook, shown with its saved outputs. To run it yourself, download it with its
   models: ``python -m sir3stoolkit tutorials <folder>`` (see :ref:`Getting the tutorials <tutorials-download-label>`).
"""

# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = "yanga-project"
copyright = "2026, Alexandru Maxiniuc"
author = "Alexandru Maxiniuc"

extensions = ["myst_parser", "sphinx_llms_txt", "sphinx_needs", "sphinxcontrib.mermaid"]
myst_enable_extensions = ["colon_fence", "attrs_block"]
source_suffix = [".md"]
exclude_patterns = ["_build", "_theme", "Thumbs.db", ".DS_Store"]

html_theme = "drawing"
html_theme_path = ["_theme"]
html_permalinks = False
html_use_index = False
html_last_updated_fmt = "%Y-%m-%d"
html_context = {
    "drawn": "www.maxiniuc.com",
    # The drawing set, in sheet order. None marks a sheet that is not issued yet.
    "sheets": [
        ("index", "Overview"),
        ("tools", "Tools"),
        ("workflows/index", "Workflows"),
        ("design/index", "Design"),
        ("glossary", "Glossary"),
        (None, "Trainings"),
        (None, "Examples"),
        ("logbook", "Logbook"),
    ],
}

# Mermaid from the local copy in _static/mermaid/, so readers' browsers call no content delivery network.
html_static_path = ["_static"]
mermaid_use_local = "mermaid/mermaid.esm.min.mjs"
# The sheet is always light paper; a dark theme would draw pale lines on it.
mermaid_light_theme = mermaid_dark_theme = "neutral"

# The need and link types of the process and the platform design, as in the SPLedY trace model.
needs_types = [
    dict(directive="activity", title="Activity", prefix="ACT_", color="#D5E8D4", style="node"),
    dict(directive="req", title="Requirement", prefix="R_", color="#BFD8D2", style="node"),
    dict(directive="arch", title="Architecture Element", prefix="A_", color="#E1D5E7", style="node"),
]
needs_links = {
    # An architecture element to the requirements it realises.
    "realises": {"incoming": "is realised by", "outgoing": "realises"},
}
# A requirement that no architecture element realises is a violation; the build runs with -W, so it fails.
needs_schema_definitions = {
    "schemas": [
        {
            "id": "req-is-realised",
            "select": {"properties": {"type": {"const": "req"}}},
            "validate": {"network_back": {"realises": {"contains": {"local": {"properties": {"type": {"const": "arch"}}}}, "minContains": 1}}},
        },
    ]
}

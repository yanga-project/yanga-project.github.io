# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = "yanga-project"
copyright = "2026, Alexandru Maxiniuc"
author = "Alexandru Maxiniuc"

extensions = ["myst_parser", "sphinx_llms_txt", "sphinx_needs", "sphinxcontrib.mermaid"]

# The SPLE Platform sheet traces requirements to their use case and to the building block that realises them.
needs_types = [
    dict(directive="uc", title="Use case", prefix="UC_", color="#C9D6EA", style="node"),
    dict(directive="req", title="Requirement", prefix="REQ_", color="#DCE8D4", style="node"),
    dict(directive="arch", title="Building block", prefix="ARCH_", color="#F1E3C4", style="node"),
]
needs_links = {
    "satisfies": dict(incoming="is satisfied by", outgoing="satisfies"),
    "realises": dict(incoming="is realised by", outgoing="realises"),
}
# A requirement no building block realises stops the build.
needs_constraints = {
    "realised": {
        "check_0": "len(realises_back) > 0",
        "severity": "REALISED",
    }
}
needs_constraint_failed_options = {"REALISED": {"on_fail": ["break"], "style": [], "force_style": False}}
needs_fields = {"constraints": {"predicates": [("type == 'req'", ["realised"])]}}
needs_id_regex = "^[A-Z][A-Z0-9_]+"
# The site loads no script from the network: Mermaid is served from _static/.
mermaid_use_local = "mermaid/mermaid.esm.min.mjs"
# Sequence diagrams keep their own width and wrap long messages, so the text stays readable.
mermaid_init_config = {"startOnLoad": False, "sequence": {"useMaxWidth": False, "wrap": True}}
# The criteria of the backlog items are checked on needs.json.
needs_build_json = True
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
        ("process/index", "SPLE Process"),
        ("platform/index", "SPLE Platform"),
        ("logbook", "Logbook"),
    ],
}

# ADR 0001: Process diagrams as Mermaid sequence diagrams

**Status:** Accepted

## Context

The Workflows sheet describes how to develop a product with a software product line, as activities done by roles and systems in order. The process needs a diagram, and it must be reviewed in pull requests like any other page. BPMN (Business Process Model and Notation) is the usual notation for processes, but its file format is XML with the layout coordinates inside.

## Decision

Each process is one Mermaid sequence diagram: one column per role or system, numbered steps, `alt` for a decision, `par` for parallel work, `loop` for rework. Under the diagram, a numbered list says what each step does and which work products it takes and produces. `sphinxcontrib-mermaid` renders the diagram from a local copy of Mermaid, so a reader's browser calls no content delivery network.

## Rejected alternatives

- **BPMN files drawn by the bpmn-js viewer.** True BPMN symbols, but a pull request shows changed coordinates instead of changed steps.
- **BPMN generated from our own text format.** True BPMN symbols from readable text, but we would own a layout engine, and a first try drew overlapping lines and labels.
- **Mermaid flowcharts with one subgraph per lane.** Readable text, but the lanes become boxes side by side and the layout is poor.
- **PlantUML activity diagrams with swimlanes.** Needs Java in the build and has no BPMN symbols either.
- **Mermaid's BPMN diagram type.** Not released yet. It can be looked at again once it ships.

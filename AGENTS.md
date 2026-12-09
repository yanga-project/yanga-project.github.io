---
backlog:
  repo: yanga-project/yanga-project.backlog
  path: .
---

# yanga-project.dev

Source of the yanga-project website. [README.md](README.md) says how to build it, add a sheet and add a logbook entry.

- **Gate:** `pypeline run`. It builds the site with warnings as errors, so a broken link or a requirement that no architecture element realises fails it.
- **Backlog:** the site has no backlog of its own. Its items live in `yanga-project/yanga-project.backlog`, at the root of that repository (see the header above).
- **No content delivery network.** The built site loads every script and font from its own files. Mermaid is a local copy in `docs/_static/mermaid/`.

# ADR 0002: Consumers take yanga-project through west and include its pages

**Status:** Accepted

## Context

A product line project wants the process and the platform design of yanga-project in its own documentation: all of it or only some pages, at a fixed version, and free to link its own needs to yanga-project's needs.

## Decision

A consumer adds yanga-project as an external dependency in a west manifest, pinned to a revision (SPLedY uses a manifest for its documentation, `doc/west.yaml`, fetched by its product line report pipeline), and includes the pages it wants in its own Sphinx build. The needs on those pages are then defined in the consumer's build, and its own needs may link to them directly. The IDs of the needs are a contract: renaming one breaks a consumer that links to it.

## Rejected alternatives

- **A `needs.json` published with the site and read by URL.** Not pinned to a version, and every consumer build needs the network.
- **A Python package that holds the pages or `needs.json`.** Pinned, but needs a release pipeline for the site repository. yanga product lines already take external dependencies with west.

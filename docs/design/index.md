# Design

{.lede}
The design of the platform: what it must do, and the parts that do it. Each requirement is realised by an architecture element; the site build fails when one is not.

## Use case: derive and test a variant

A product line has one feature model and shared components. Its developers derive a variant from it, build the variant for a target platform and test it.

```{req} Derive a variant from one feature model
:id: R_DERIVE_VARIANT

The platform derives a variant from a feature selection made in one feature model.
```

```{req} Build a variant for a target platform
:id: R_BUILD_VARIANT

The platform builds a variant for a target platform.
```

```{req} Test a variant with a report
:id: R_TEST_VARIANT

The platform runs the tests of a variant and writes a test report.
```

## Architecture elements

```{arch} yanga-core
:id: A_YANGA_CORE
:realises: R_DERIVE_VARIANT, R_TEST_VARIANT

The product line concepts: feature model, variant configuration and reports.
```

```{arch} yanga
:id: A_YANGA
:realises: R_BUILD_VARIANT, R_TEST_VARIANT

The build system backend: the CMake build of a variant and its test runs.
```

## Decision records

```{toctree}
:glob:
:maxdepth: 1
decisions/*
```

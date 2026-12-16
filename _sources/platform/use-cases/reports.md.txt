# Get documentation and reports for every product and platform

```{uc} Get documentation and reports for every product and platform
:id: UC_REPORTS

The team has to show what it built and how well it is verified, for each product and for the product line as a whole. It wants the documentation and the verification results produced by the pipeline, not written by hand.
```

## Report of a variant

```{req} Report of a variant
:id: REQ_REPORT_VARIANT
:satisfies: UC_REPORTS

A report is built for each variant on every platform that is relevant for the variant.
```

Which platforms are relevant is decided for each variant, by what the variant is used for: the product, integration tests, simulations.

## Documentation of the components

```{req} Documentation of the components
:id: REQ_REPORT_COMPONENT_DOCUMENTATION
:satisfies: UC_REPORTS

The report of a variant contains the documentation of each component of the variant.
```

The documentation of a product is put together from the documentation of its parts, in the same way as its code.

## Report configured by the feature selection

```{req} Report configured by the feature selection
:id: REQ_REPORT_FEATURE_CONFIGURATION
:satisfies: UC_REPORTS

The report of a variant shows only the parts that are relevant for the feature selection of the variant.
```

The report describes the variant as it is built, without the parts the variant does not have.

## Artifacts for the report

```{req} Artifacts for the report
:id: REQ_REPORT_ARTIFACTS
:satisfies: UC_REPORTS

A pipeline step can register artifacts that are relevant for the report, such as test results, coverage and traceability data.
```

The report is put together from what the steps of the pipeline produce, so a new kind of result needs no change to the report build.

## Traceable elements

```{req} Traceable elements
:id: REQ_REPORT_TRACE_ELEMENTS
:satisfies: UC_REPORTS

A user can define elements of different types, each with an ID, and links between them. The report shows the elements and their links.
```

A reader follows the links from one element to the elements related to it.

## Trace schema

```{req} Trace schema
:id: REQ_REPORT_TRACE_SCHEMA
:satisfies: UC_REPORTS

A user can define a schema for the links between the element types. The report build validates the elements against the schema and reports missing links.
```

A gap in the traceability is found by the build, not by a reader.

## Aggregated report of a variant

```{req} Aggregated report of a variant
:id: REQ_REPORT_VARIANT_AGGREGATED
:satisfies: UC_REPORTS

One aggregated report for a variant contains the information from all platforms the variant was built for.
```

Some requirements are tested on one platform and others on another, so the report of one platform shows only a part of the traceability. Only the aggregated report shows the full picture for the variant.

## Report of the product line

```{req} Report of the product line
:id: REQ_REPORT_PRODUCT_LINE
:satisfies: UC_REPORTS

One report for the product line links the report of every built variant.
```

A reader starts from the product line and reaches each product.

## Pages of the project

```{req} Pages of the project
:id: REQ_REPORT_PROJECT_PAGES
:satisfies: UC_REPORTS

A project can add pages of its own to the reports.
```

A project documents what belongs to the product line as a whole, next to what is generated.

# Capture what the products have in common and where they differ

```{uc} Capture what the products have in common and where they differ
:id: UC_FEATURE_MODEL

The team sells several products from one product line. It wants to define in one place which features exist, which values they can take and how they depend on each other, and to record for each variant what it selects.
```

## Feature toggle

```{req} Feature toggle
:id: REQ_FEATURE_TOGGLE
:satisfies: UC_FEATURE_MODEL

A user can define a feature toggle that switches one feature on or off for the whole product line.
```

A toggle is the smallest unit of variability: a variant has the feature or does not have it. Every artifact that differs between variants is switched by the same toggle.

## Feature parameter

```{req} Feature parameter
:id: REQ_FEATURE_PARAMETER
:satisfies: UC_FEATURE_MODEL

A user can define a feature parameter: a value with a range.
```

A feature parameter is a value the team adjusts to what a customer needs. The range limits it to the values the product line supports.

## Feature dependencies

```{req} Feature dependencies
:id: REQ_FEATURE_DEPENDENCIES
:satisfies: UC_FEATURE_MODEL

A user can define that a feature depends on another feature.
```

A dependency says that a feature is available only when another feature is selected.

## Default values

```{req} Default values
:id: REQ_FEATURE_DEFAULTS
:satisfies: UC_FEATURE_MODEL

Every feature has a default value.
```

A new feature then has a defined value in every existing variant, and no variant has to be touched when a feature is added.

## Feature selection in its own file

```{req} Feature selection in its own file
:id: REQ_FEATURE_SELECTION_FILE
:satisfies: UC_FEATURE_MODEL

A feature selection is a file separate from the feature model. Its values override the defaults for one configuration.
```

The feature model belongs to the whole product line; a selection belongs to one configuration. Kept apart, a change to one does not touch the other.

## Feature selection of a variant

```{req} Feature selection of a variant
:id: REQ_VARIANT_FEATURE_SELECTION
:satisfies: UC_FEATURE_MODEL

The definition of a variant names the feature selection of that variant.
```

The components and the feature selection of a variant are defined in one place, the variant model.

## Export for every artifact

```{req} Export for every artifact
:id: REQ_FEATURE_EXPORT
:satisfies: UC_FEATURE_MODEL

The feature configuration of a variant is exported in different formats that the artifacts of the product line use.
```

Code, documentation and tests are all configured from the same selection. Each needs it in a form it can use.

## Text format

```{req} Text format
:id: REQ_FEATURE_TEXT_FORMAT
:satisfies: UC_FEATURE_MODEL

The feature model and every feature selection are text files.
```

Text files are reviewed and versioned like code, and a difference between two revisions can be read.

## Graphical editor

```{req} Graphical editor
:id: REQ_FEATURE_EDITOR
:satisfies: UC_FEATURE_MODEL

A user can view and edit the feature configuration of a variant in a graphical editor.
```

The editor shows only the values the feature model allows, so a user does not need to know the text format.

## Compare variants

```{req} Compare variants
:id: REQ_FEATURE_COMPARE
:satisfies: UC_FEATURE_MODEL

A user can compare the feature selections of several variants.
```

The differences between variants are read from the selections, without reading and comparing files side by side.

## Feature selection in the report

```{req} Feature selection in the report
:id: REQ_FEATURE_REPORT
:satisfies: UC_FEATURE_MODEL

The report of a variant contains the feature selection the variant was built with.
```

A reader of the report sees the feature configuration of the variant without access to the project files.

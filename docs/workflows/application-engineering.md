# Application engineering

{.lede}
One variant is derived from the shared parts of the product line, built for its target platform, tested and released.

```{mermaid}
sequenceDiagram
    autonumber
    actor PM as Product manager
    actor VD as Variant developer
    participant CI
    actor RM as Release manager
    Note over PM,VD: product requirements
    VD->>VD: Derive the variant
    loop until every test passes
        VD->>CI: Build the variant
        CI->>CI: Test the variant
    end
    Note over CI,RM: built variant, test report
    RM->>PM: Release the variant
```

## Activities

The numbers are the steps of the diagram.

```{activity} 1 · Derive the variant
:id: ACT_DERIVE_VARIANT

The variant developer selects the features of the variant from the feature model.

- Takes: product requirements, feature model.
- Produces: feature selection.
```

```{activity} 2 · Build the variant
:id: ACT_BUILD_VARIANT

CI builds the variant from its feature selection and the shared components, for its target platform.

- Takes: feature selection, shared components, target platform.
- Produces: built variant.
```

```{activity} 3 · Test the variant
:id: ACT_TEST_VARIANT

CI runs the tests of the variant on the built variant. When a test fails, the variant developer changes the variant and hands it to CI again (step 2).

- Takes: built variant, tests of the variant.
- Produces: test report.
```

```{activity} 4 · Release the variant
:id: ACT_RELEASE_VARIANT

The release manager checks that every test passed and releases the built variant to the product manager.

- Takes: built variant, test report.
- Produces: released variant.
```

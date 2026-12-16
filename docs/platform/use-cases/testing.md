# Test the components and the variants

```{uc} Test the components and the variants
:id: UC_TESTING

A developer wants to know whether a component, several components together, or a whole variant work, after every change. They want to define the tests next to what they test, and to run them with the pipeline.
```

## Tests of a component

```{req} Tests of a component
:id: REQ_TEST_COMPONENT
:satisfies: UC_TESTING

A user can define tests for a component, in the definition of that component.
```

The tests belong to the component and go with it into every variant that uses it.

## Tests of an integration of components

```{req} Tests of an integration of components
:id: REQ_TEST_INTEGRATION
:satisfies: UC_TESTING

A user can define a component that integrates other components and holds the tests of that integration.
```

Some behaviour shows only when several components work together. The integrating component tests them together, and the integrated components stay unchanged.

## Tests of a variant

```{req} Tests of a variant
:id: REQ_TEST_VARIANT
:satisfies: UC_TESTING

A user can define tests for a variant.
```

A variant is tested as a whole, in the configuration that is delivered.

## Test frameworks

```{req} Test frameworks
:id: REQ_TEST_FRAMEWORKS
:satisfies: UC_TESTING

A user can define tests for different test frameworks.
```

Different kinds of tests are written with different test frameworks.

## Tests with the configuration of the variant

```{req} Tests with the configuration of the variant
:id: REQ_TEST_VARIANT_CONFIGURATION
:satisfies: UC_TESTING

The tests of a component are built with the feature configuration of the selected variant.
```

A component is tested the way it is configured in the product, not in a configuration made only for the test.

## Run the tests of a variant

```{req} Run the tests of a variant
:id: REQ_TEST_RUN_VARIANT
:satisfies: UC_TESTING

One command builds and runs all tests of a variant.
```

One result says whether the variant as a whole passes.

## Run the tests of one component

```{req} Run the tests of one component
:id: REQ_TEST_RUN_COMPONENT
:satisfies: UC_TESTING

A user can build and run the tests of one component of a variant without the tests of the other components.
```

A developer who works on one component gets its result quickly.

## Test results in the report

```{req} Test results in the report
:id: REQ_TEST_REPORT
:satisfies: UC_TESTING

The report of a variant contains the test results and the code coverage of each component of the variant.
```

A reader of the report sees how well each part of the variant is tested.

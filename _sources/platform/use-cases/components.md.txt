# Split the functionality into components that the variants share

```{uc} Split the functionality into components that the variants share
:id: UC_COMPONENTS

The team builds the functionality of its products once and uses it in several variants. It wants to define each unit of functionality on its own, and to say for each variant which units it is built from.
```

## Component definition

```{req} Component definition
:id: REQ_COMPONENT_DEFINITION
:satisfies: UC_COMPONENTS

A user can define a component with its sources, its tests and its documentation.
```

Everything that belongs to one unit of functionality is defined in one place, so the unit is used, tested and documented as a whole.

## Component dependencies

```{req} Component dependencies
:id: REQ_COMPONENT_DEPENDENCIES
:satisfies: UC_COMPONENTS

A user can define which other components a component requires.
```

A variant that selects a component gets the components it requires without naming them.

## Component groups

```{req} Component groups
:id: REQ_COMPONENT_GROUPS
:satisfies: UC_COMPONENTS

A user can define a component that groups other components.
```

A function of a product often consists of several components that are only used together. A group lets a variant select such a function as a whole, so no variant selects one part and misses another.

## Alias components

```{req} Alias components
:id: REQ_COMPONENT_ALIAS
:satisfies: UC_COMPONENTS

A user can give a component an alias and refer to a component by its alias.
```

Several components can fill the same role. The other components refer to the role, and the selection decides which component fills it.

## External components

```{req} External components
:id: REQ_COMPONENT_EXTERNAL
:satisfies: UC_COMPONENTS

A user can define a component whose sources come from an external repository at a fixed version, with the location of that repository.
```

A component shared with other SPLs is used without copying it. The fixed version keeps the build reproducible.

## Components of a variant

```{req} Components of a variant
:id: REQ_VARIANT_COMPONENTS
:satisfies: UC_COMPONENTS

The definition of a variant names the components of that variant.
```

What a variant is built from is defined in one place, the variant model.

## Definition next to the code

```{req} Definition next to the code
:id: REQ_COMPONENT_DEFINITION_FILES
:satisfies: UC_COMPONENTS

The component definitions can be spread over several files across the project.
```

A component is defined next to its code, and adding a component changes no central file.

## Feature configuration in a component

```{req} Feature configuration in a component
:id: REQ_COMPONENT_FEATURE_CONFIGURATION
:satisfies: UC_COMPONENTS

The feature configuration of a variant is available to every component of that variant.
```

A component adapts to a variant through the features, not through a copy of the component for each variant.

## Components in the report

```{req} Components in the report
:id: REQ_COMPONENT_REPORT
:satisfies: UC_COMPONENTS

The report of a variant lists the components the variant was built from.
```

A reader of the report sees what the variant consists of without access to the project files.

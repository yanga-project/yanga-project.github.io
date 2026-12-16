# Keep the platform features apart from the product features

```{uc} Keep the platform features apart from the product features
:id: UC_FEATURE_SCOPES

The features of a product line have two scopes. Product features are what a customer sees. Platform features are how one platform realises the product, and setting them takes know-how of that platform. The team wants the two kept apart, so that application code does not come to depend on the options of one platform, and each selection is changed by its owner.
```

## Two feature models

```{req} Two feature models
:id: REQ_FEATURE_SCOPE_MODELS
:satisfies: UC_FEATURE_SCOPES

The product features and the features of a platform are defined in two separate feature models.
```

Application code reads only the product features, so it cannot come to depend on the options of one platform.

## Feature models independent of each other

```{req} Feature models independent of each other
:id: REQ_FEATURE_SCOPE_INDEPENDENT
:satisfies: UC_FEATURE_SCOPES

Each feature model is complete on its own. Neither one includes the other or refers to it.
```

A model is viewed and edited alone, by the person who owns it.

## Feature model of a platform

```{req} Feature model of a platform
:id: REQ_PLATFORM_FEATURE_MODEL
:satisfies: UC_FEATURE_SCOPES

A platform can have a feature model of its own.
```

The platform features belong to one platform. A platform without features of its own has no such model.

## Feature selection of a platform

```{req} Feature selection of a platform
:id: REQ_PLATFORM_FEATURE_SELECTION
:satisfies: UC_FEATURE_SCOPES

A platform with a feature model of its own has a feature selection for it, which holds for every variant built for that platform.
```

The platform engineer sets the platform features once, for all variants.

## Feature selection of a variant for a platform

```{req} Feature selection of a variant for a platform
:id: REQ_VARIANT_PLATFORM_FEATURE_SELECTION
:satisfies: UC_FEATURE_SCOPES

A variant can have a feature selection for the feature model of one platform, which overrides the feature selection of that platform.
```

A variant changes only the values it needs differently on that platform.

## One feature model for each selection

```{req} One feature model for each selection
:id: REQ_FEATURE_SELECTION_ONE_MODEL
:satisfies: UC_FEATURE_SCOPES

Every feature selection belongs to exactly one feature model and sets no feature of the other.
```

A change to the platform does not touch the product selection of a variant, and a change to a variant does not touch the platform.

## Each selection edited on its own

```{req} Each selection edited on its own
:id: REQ_FEATURE_SCOPE_EDIT
:satisfies: UC_FEATURE_SCOPES

A user can view and edit each of the three feature selections on its own.
```

Each selection is changed by its owner without opening the others.

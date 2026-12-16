# Build the existing variants for a new platform without changing them

```{uc} Build the existing variants for a new platform without changing them
:id: UC_NEW_PLATFORM

The team gets a new target hardware, or wants a new test environment. It wants to build the variants it already has for the new platform, while the variants and their components stay as they are.
```

## Existing variants on a new platform

```{req} Existing variants on a new platform
:id: REQ_NEW_PLATFORM_VARIANTS
:satisfies: UC_NEW_PLATFORM

An existing variant builds for a newly defined platform without a change to the variant or to its components.
```

The work for a new platform is the platform. What is already tested stays untouched.

## Another build system

```{req} Another build system
:id: REQ_NEW_PLATFORM_BUILD_SYSTEM
:satisfies: UC_NEW_PLATFORM

A new platform can use another build system than the existing platforms.
```

The choice of a platform is not limited by the build system the product line started with.

## Model without a build system

```{req} Model without a build system
:id: REQ_MODEL_BUILD_SYSTEM_INDEPENDENT
:satisfies: UC_NEW_PLATFORM

The definitions of the features, variants, components and platforms contain nothing that belongs to one build system.
```

The definitions stay valid when a build system is added or replaced. What a build system needs is generated from them.

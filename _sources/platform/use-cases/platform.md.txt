# Design a platform

```{uc} Design a platform
:id: UC_PLATFORM

A platform engineer provides what a variant is built for: a target hardware with its software environment, or a test environment on the host machine. They want to define the platform once, apart from the variants, so that every variant can be built for it.
```

## Platform definition

```{req} Platform definition
:id: REQ_PLATFORM_DEFINITION
:satisfies: UC_PLATFORM

A user can define a platform apart from the variants.
```

A platform and a variant have different owners and change for different reasons.

## Components of a platform

```{req} Components of a platform
:id: REQ_PLATFORM_COMPONENTS
:satisfies: UC_PLATFORM

A platform can bring components of its own.
```

What belongs to the hardware or to the test environment is part of the platform, not of any variant.

## Tools of a platform

```{req} Tools of a platform
:id: REQ_PLATFORM_TOOLS
:satisfies: UC_PLATFORM

A platform can declare the tools and the external repositories it needs. They are installed before the build.
```

A user builds for a platform without setting up its tools by hand.

## Build of a platform

```{req} Build of a platform
:id: REQ_PLATFORM_BUILD
:satisfies: UC_PLATFORM

A platform defines its build system, its toolchain and the build types it allows.
```

How a variant is built is knowledge of the platform. The variant does not carry it.

## Pipeline of a platform

```{req} Pipeline of a platform
:id: REQ_PLATFORM_PIPELINE
:satisfies: UC_PLATFORM

A platform can define the steps that build a variant for it.
```

The steps differ between platforms. A platform with its own pipeline runs only its own steps, and the pipelines of the other platforms stay as they are.

## Steps of the project

```{req} Steps of the project
:id: REQ_PLATFORM_OWN_STEPS
:satisfies: UC_PLATFORM

A user can add a step of their own to a pipeline.
```

A project covers a need of its own without waiting for a new release of the tools.

## Components and configuration of a variant for one platform

```{req} Components and configuration of a variant for one platform
:id: REQ_VARIANT_PLATFORM_ADDITIONS
:satisfies: UC_PLATFORM

A variant can name components and configuration that apply on one platform only.
```

A variant sometimes needs something on one platform that it does not need on the others.

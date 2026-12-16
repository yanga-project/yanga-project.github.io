# Build a variant for a platform with one command

```{uc} Build a variant for a platform with one command
:id: UC_BUILD_VARIANT

A user wants to build one variant for one platform, on a developer machine or in continuous integration. The user selects what to build: the variant, the platform and the build target. The pipeline then runs for that selection.
```

## User selection

```{req} User selection
:id: REQ_BUILD_USER_SELECTION
:satisfies: UC_BUILD_VARIANT

A user can select a variant, a platform and a build target. This user selection defines the scope of the pipeline run.
```

Each of the three is chosen from what the product line defines.

## Build type

```{req} Build type
:id: REQ_BUILD_TYPE
:satisfies: UC_BUILD_VARIANT

A user can select a build type that the selected platform allows.
```

A build type is a named set of build options. The definition of a platform lists the build types that are available for it.

## One command

```{req} One command
:id: REQ_BUILD_ONE_COMMAND
:satisfies: UC_BUILD_VARIANT

One command builds the selected scope, starting from a fresh checkout of the project.
```

The command installs what is missing before it builds. A developer machine and continuous integration run the same command.

## Command independent of the build system

```{req} Command independent of the build system
:id: REQ_BUILD_SAME_COMMAND
:satisfies: UC_BUILD_VARIANT

The command that builds a variant is the same for every platform, whichever build system the platform uses.
```

The build system is the tool that compiles and links, and each platform names the one it uses in its definition. A user builds for a platform without learning its build system.

## Separate build output

```{req} Separate build output
:id: REQ_BUILD_OUTPUT
:satisfies: UC_BUILD_VARIANT

The build output of each combination of variant, platform and build type is kept apart.
```

A change of the selection neither overwrites nor mixes the output of an earlier pipeline run.

## Unknown variant or platform

```{req} Unknown variant or platform
:id: REQ_BUILD_UNKNOWN_SELECTION
:satisfies: UC_BUILD_VARIANT

A user selection that names a variant or a platform the product line does not define is rejected before the pipeline runs, with the unknown name in the message.
```

A wrong user selection is reported before the pipeline runs, not as a failure of one of its steps.

## Information for other tools

```{req} Information for other tools
:id: REQ_BUILD_INFORMATION
:satisfies: UC_BUILD_VARIANT

The variants, the platforms and the build targets that can be built are available in a machine-readable form.
```

An IDE or a graphical user interface offers the possible user selections without reading the project files itself.

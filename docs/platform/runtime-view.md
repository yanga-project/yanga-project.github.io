# Runtime view

A runtime view shows how the building blocks work together for one use case. Each chapter below takes one use case and shows it as a sequence diagram. The numbers give the order in which the blocks hand things to each other.

## Describe the product line in definition files

Every command of the user interface starts like this. The diagram shows how the definition files are found and read.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    User->>UI: 1. A command for the project folder
    UI->>Parser: 2. The project folder and its search settings
    Parser->>Parser: 3. Find the files with the set name outside the left-out folders
    Parser->>Parser: 4. Read each file and check its format
    alt Every file fits the format
        Parser->>SM: 5. The variants, platforms and components of all files
    else A file does not fit the format
        Parser-->>UI: 6. The error position in that file
    end
```

## Capture what the products have in common and where they differ

A user changes the feature selection of a variant and builds the variant.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant Reports
    User->>UI: 1. Variant, platform and build target
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The variants, platforms and components
    UI->>Pipeline: 4. Start the pipeline for this selection
    Pipeline->>FC: 5. Generate the feature configuration
    SM->>FC: 6. The variant with its components and the files they name
    FC->>FC: 7. Read the feature model and the feature selection of the variant
    FC->>FC: 8. Check the dependencies and fill in the defaults
    FC->>Pipeline: 9. A header file for the code, and data and a document for the report
    Pipeline->>BSG: 10. Generate the build, with the header file for every component
    Pipeline->>Reports: 11. The feature configuration, for the report of the variant
```

## Split the functionality into components that the variants share

A user adds or changes a component and builds a variant that uses it.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: 1. Variant, platform and build target
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The components of all files, the variants and the platforms
    UI->>SM: 4. Check the user selection
    UI->>Pipeline: 5. Start the pipeline for this selection
    Pipeline->>Installers: 6. Fetch the external components
    Installers->>Pipeline: 7. The folder of each fetched repository
    Pipeline->>FC: 8. Generate the feature configuration of the variant
    FC->>Pipeline: 9. The generated feature configuration, for every component
    Pipeline->>BSG: 10. Generate the build
    BSG->>SM: 11. The components of the variant on this platform
    SM->>SM: 12. Resolve groups, aliases and external folders
    SM-->>BSG: 13. Each component with sources, tests and include folders
    BSG->>BSG: 14. One library for each component, and the product from them
    Pipeline->>BR: 15. Configure and run the build
```

## Build a variant for a platform with one command

A user, or continuous integration, builds one variant for one platform.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: 1. Variant, platform, build target and build type
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The variants, platforms and components
    UI->>SM: 4. Check the user selection
    alt The variant and the platform are known
        UI->>Pipeline: 5. Start the pipeline for this selection
        Pipeline->>Installers: 6. Install the tools and fetch the external repositories
        Pipeline->>FC: 7. Generate the feature configuration of the variant
        Pipeline->>BSG: 8. Generate the build of the variant for the platform
        Pipeline->>BR: 9. Configure and run the build
        BR->>BR: 10. Keep the output in the folder of this combination
    else The variant or the platform is unknown
        SM-->>UI: 11. The unknown name
    end
```

## Test the components and the variants

A developer runs the tests of a variant, or of one of its components, on a test platform.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: 1. Variant, test platform, test target and maybe one component
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The variants, platforms and components
    UI->>Pipeline: 4. Start the pipeline for this selection
    Pipeline->>Installers: 5. Install the tools and fetch the test frameworks
    Pipeline->>FC: 6. Generate the feature configuration of the variant
    FC->>Pipeline: 7. The generated feature configuration
    Pipeline->>BSG: 8. Generate the test build
    SM->>BSG: 9. The tests of each component and of the variant
    BSG->>BSG: 10. Test builds with the feature configuration of the variant
    Pipeline->>BR: 11. Build and run the tests of the variant or of one component
    BR->>BR: 12. Keep results and coverage in the folder of this combination
```

## Design a platform

A platform engineer changes the definition of a platform and builds a variant for it.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: 1. Variant, platform, build target and build type
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The platform with its tools, components, steps and generators
    UI->>SM: 4. Check the user selection
    UI->>Pipeline: 5. Start the pipeline for this selection
    Pipeline->>SM: 6. The steps of the platform
    SM-->>Pipeline: 7. The steps of the platform, or else those of the project
    Pipeline->>Pipeline: 8. Load each step by its name
    Pipeline->>Installers: 9. Install the tools of the platform
    Pipeline->>BSG: 10. Generate the build with the generators of the platform
    SM->>BSG: 11. The components of the variant and of the platform
    Pipeline->>BR: 12. Configure and run the build with the toolchain of the platform
```

## Keep the platform features apart from the product features

A user opens one feature selection in the editor: the product selection of a variant, or the selection of a variant for one platform. The other selections stay closed.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant FC as Feature configuration
    User->>UI: 1. A variant, and a platform for the platform features
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The feature models, the platforms and the variants
    UI->>SM: 4. Check the user selection
    UI->>Pipeline: 5. Start the editor for this selection
    Pipeline->>SM: 6. The steps that open the feature model of this selection
    SM-->>Pipeline: 7. The steps of the platform model, or else of the product model
    Pipeline->>FC: 8. Open the editor
    SM->>FC: 9. The variant with its components and the files they name
    FC->>FC: 10. Read the feature model and the one selection of the variant for it
    FC->>FC: 11. Save the changes into this selection only
```

## Build the existing variants for a new platform without changing them

The team adds a platform with another build system and builds an existing variant for it. The variant and its components stay as they are.

```{mermaid}
sequenceDiagram
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: 1. Existing variant, new platform and build target
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The variants, platforms and components
    UI->>SM: 4. Check the user selection
    UI->>Pipeline: 5. Start the pipeline for this selection
    Pipeline->>SM: 6. The steps of the new platform
    Pipeline->>Installers: 7. Install the tools of the new platform
    Pipeline->>FC: 8. Generate the feature configuration of the variant
    Pipeline->>BSG: 9. Generate the build with the generators of the new platform
    SM->>BSG: 10. The components of the variant, unchanged
    BSG->>BSG: 11. Write the build for the build system of the new platform
    Pipeline->>BR: 12. Run the build with that build system
```

## Get documentation and reports for every product and platform

Continuous integration builds the report of a variant on one platform.

```{mermaid}
sequenceDiagram
    actor CI as Continuous integration
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    participant Reports
    CI->>UI: 1. Variant, platform and the report target
    UI->>Parser: 2. Read the definition files
    Parser->>SM: 3. The variants, platforms and components
    UI->>Pipeline: 4. Start the pipeline for this selection
    Pipeline->>FC: 5. Generate the feature configuration of the variant
    FC->>Pipeline: 6. The feature configuration, for the report
    Pipeline->>BSG: 7. Generate the build
    BSG->>Pipeline: 8. The files each component build makes for the report
    Pipeline->>Reports: 9. The files for the report and the feature configuration
    SM->>Reports: 10. The components of the variant
    Reports->>Reports: 11. Write the report configuration of this build
    Pipeline->>BR: 12. Run the report target
    BR->>Reports: 13. Start the report build of the variant
    Reports->>Reports: 14. Write the report of the variant
```

# Runtime view

The runtime view shows the building blocks at work in two scenarios, each a different flow through the blocks. Every other use case is the main flow with another target or other data, so what is notable about it is part of the main flow, such as a new platform. Each diagram is followed by what is notable in it. A dashed arrow is an answer or a result given back. The SPL model never asks another block: it takes what the Parser reads and answers the requests of the other blocks.

## Build a variant for a platform with one command

A user, or continuous integration, builds one variant for one platform. This is the main flow of the platform: every build command takes this path, up to the step it names.

```{mermaid}
sequenceDiagram
    autonumber
    actor User
    participant UI as User interface
    participant Parser
    participant SM as SPL model
    participant Pipeline
    participant Installers
    participant FC as Feature configuration
    participant BSG as Build system generators
    participant BR as Build runner
    User->>UI: Variant, platform, build target and build type
    UI->>Parser: The project folder and its search settings
    alt A file does not fit the format
        Parser-->>UI: The error position in that file
    else Every file fits the format
        Parser->>SM: The variants, platforms and components
        UI->>SM: The user selection to check
        alt The variant or the platform is unknown
            SM-->>UI: The unknown name
        else The selection is known
            UI->>Pipeline: The user selection to run
            Pipeline->>SM: Which steps does the platform run?
            SM-->>Pipeline: The steps of the platform, and its tools and external repositories
            Pipeline->>Installers: The tools and the external repositories
            Installers-->>Pipeline: The folder of each fetched repository
            alt The platform has no configuration system of its own
                Pipeline->>FC: Generate the feature configuration
                FC->>SM: Which files does the variant name?
                SM-->>FC: The variant with its components and the files they name
                FC-->>Pipeline: A header file for the code, and data and a document for the report
            else The platform configures itself
                Pipeline->>FC: Hand the selection to the platform
                FC->>SM: Which files does the variant name?
                SM-->>FC: The variant with its components and the files they name
                FC-->>Pipeline: The selection in the format of the platform
            end
            Pipeline->>BSG: The order to generate, with the feature configuration
            BSG->>SM: Which components does the variant have on this platform?
            SM-->>BSG: The components with their sources, tests and include folders
            BSG->>BSG: Write the build in the build system the platform names
            BSG-->>Pipeline: The generated build
            Pipeline->>BR: The generated build, the build target and the build type
            BR->>BR: Keep the output in the folder of this combination
        end
    end
```

What is notable:

- Nothing runs before the selection is checked. A file in the wrong format or an unknown variant or platform stops at the user interface, before any tool is installed or any file is written.
- The pipeline has no fixed list of steps. It asks the SPL model for the steps of the platform, and the installers, the feature configuration, the build system generators and the build runner are those steps. The same command therefore builds every variant on every platform.
- The SPL model describes components without a build system. The build system generators write the build in the build system the platform names. A new platform therefore builds the existing variants with no change to the variants or their components: it brings its own steps, tools and build system through the SPL model.
- A platform with its own configuration system gets the feature selection handed over in its own format, instead of a generated header file.
- The pipeline carries the results of one step to the next: for example the feature configuration and the generated build. For the rest, the feature configuration and the build system generators ask the SPL model.
- The output of each combination of variant, platform, build target and build type has its own folder, so two builds never overwrite each other.

## Keep the platform features apart from the product features

A user opens one feature selection in the editor. The scenario starts after the user selection is checked, as in the first scenario.

```{mermaid}
sequenceDiagram
    autonumber
    participant Pipeline
    participant SM as SPL model
    participant FC as Feature configuration
    Note over Pipeline,FC: The selection names a variant, and a platform for the platform features
    Pipeline->>FC: Open the editor
    FC->>SM: Which files does the variant name?
    SM-->>FC: The variant with its components and the files they name
    alt The product selection of the variant
        FC->>FC: Take the product feature model and the product selection of the variant
    else The selection of the platform
        FC->>FC: Take the feature model of the platform and its selection
    else The selection of the variant for that platform
        FC->>FC: Take the feature model of the platform and the selection of the variant for it
    end
    FC->>FC: Open the editor on this one model and this one selection
    Note over FC: The user changes the selection in the editor
    FC->>FC: Save the changes into this selection only
```

What is notable:

- The product features and the platform features are two feature models, and every selection belongs to exactly one of them. The editor therefore never shows both: the owner of a selection changes it without opening the others.
- A platform has one selection for all variants. A variant has its own selection for that platform only where it needs other values, and that selection overrides the one of the platform.
- The editor is opened through the pipeline, like a build, so the same selection check runs first.
- The split also holds when the variant is built: the code reads only the product features, so it cannot come to depend on the options of one platform.

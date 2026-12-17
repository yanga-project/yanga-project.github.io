# Building blocks

A building block is one functional part of the SPLE platform. Each block has one responsibility. Together, the blocks fulfil the requirements of the use cases. Each block below lists the requirements it realises and its interfaces. A block whose responsibility hides inner parts also has an "Inside" chapter: its inner blocks, how they depend on each other, and why it is split this way. The other blocks stay closed.

## Overview

```{mermaid}
flowchart LR
    UI[User<br>interface] --> Parser
    UI --> Pipeline
    UI --> SM[SPL model]
    Parser --> SM
    Pipeline --> SM
    Pipeline --> Installers
    Pipeline --> FC[Feature<br>configuration]
    Pipeline --> BSG[Build system<br>generators]
    Pipeline --> BR[Build<br>runner]
    Pipeline --> Reports
    BR --> Reports
    FC --> SM
    BSG --> SM
    Reports --> SM
    UI --> PI[Project<br>information]
    UI --> FC
    PI --> SM
```

An arrow points from a block to a block it uses.

Why these blocks:

- The Parser reads the files and the SPL model holds what they describe, so the model does not depend on the format of the files.
- The Feature configuration is a block of its own, because features have their own models, selections and editor, apart from the variants and components.
- The Pipeline only runs steps in order. Installers, Feature configuration, Build system generators, Build runner and Reports are steps, so a platform can replace or add steps without changing the Pipeline.
- The User interface only takes the user selection. The command line and the graphical user interface therefore start the same blocks.
- Project information is a block of its own, because an IDE needs the variants and platforms without running a build.

The blocks are functional parts of the platform. Where their code lives is left out.

## Parser

```{arch} Parser
:id: ARCH_BB_PARSER
:realises: REQ_DEFINITION_FILES_LOCATION, REQ_DEFINITION_FILES_EXCLUDE, REQ_DEFINITION_FILES_NAME, REQ_COMPONENT_DEFINITION_FILES

Finds the definition files of the product line in the project folder, reads them and reports a file that does not fit the format.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| User interface | The project folder and its search settings | The error position in a file that does not fit the format |
| SPL model | - | The variants, platforms and components |

## SPL model

```{arch} SPL model
:id: ARCH_BB_SPL_MODEL
:realises: REQ_BUILD_UNKNOWN_SELECTION, REQ_COMPONENT_DEFINITION, REQ_COMPONENT_DEPENDENCIES, REQ_COMPONENT_GROUPS, REQ_COMPONENT_ALIAS, REQ_VARIANT_COMPONENTS, REQ_NEW_PLATFORM_VARIANTS, REQ_PLATFORM_DEFINITION, REQ_PLATFORM_COMPONENTS, REQ_VARIANT_PLATFORM_ADDITIONS, REQ_TEST_INTEGRATION, REQ_MODEL_BUILD_SYSTEM_INDEPENDENT

The variants, platforms and components of the product line in memory, with the components of each variant resolved (groups, aliases, dependencies, platform components). It rejects a user selection that names an unknown variant or platform.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Parser | The variants, platforms and components | - |
| User interface | The user selection to check | An unknown variant or platform, by name |
| Pipeline | - | The steps of the platform, and its tools and external repositories |
| Feature configuration | - | The variant with its components and the files they name |
| Build system generators | - | The components of the variant on this platform, with their sources, tests and include folders |
| Reports | - | The components of the variant |
| Project information | - | The variants, platforms and build targets |

## Feature configuration

```{arch} Feature configuration
:id: ARCH_BB_FEATURE_CONFIGURATION
:realises: REQ_COMPONENT_FEATURE_CONFIGURATION, REQ_FEATURE_TOGGLE, REQ_FEATURE_PARAMETER, REQ_FEATURE_DEPENDENCIES, REQ_FEATURE_DEFAULTS, REQ_FEATURE_SELECTION_FILE, REQ_VARIANT_FEATURE_SELECTION, REQ_FEATURE_EXPORT, REQ_FEATURE_TEXT_FORMAT, REQ_FEATURE_EDITOR, REQ_FEATURE_COMPARE, REQ_FEATURE_REPORT, REQ_FEATURE_SCOPE_MODELS, REQ_FEATURE_SCOPE_INDEPENDENT, REQ_PLATFORM_FEATURE_MODEL, REQ_PLATFORM_FEATURE_SELECTION, REQ_VARIANT_PLATFORM_FEATURE_SELECTION, REQ_FEATURE_SELECTION_ONE_MODEL, REQ_FEATURE_SCOPE_EDIT, REQ_VARIANT_PLATFORM_ADDITIONS, REQ_REPORT_FEATURE_CONFIGURATION, REQ_TEST_VARIANT_CONFIGURATION

Reads the feature models and the feature selection of a variant and a platform, checks the dependencies, and generates the files that give the selection to the build, the code and the reports. It also opens the editor and compares two selections.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Pipeline | Generate the feature configuration, hand the selection to a platform that configures itself, or open the editor | A header file for the code, and data and a document for the report, or the selection in the format of the platform |
| SPL model | The variant with its components and the files they name | - |
| User interface | Two selections to compare | The differences between the two selections |

### Inside

```{mermaid}
flowchart LR
    Pipeline --> Gen
    Pipeline --> Hand
    Pipeline --> Edit
    UI[User<br>interface] --> Cmp
    subgraph FC[Feature configuration]
        Gen[Configuration<br>generator] --> Find[Model and<br>selection finder]
        Gen --> Check[Selection<br>checker]
        Hand[Platform selection<br>hand-over] --> Find
        Edit[Editor<br>launcher] --> Find
        Cmp[Selection<br>compare] --> Find
        Cmp --> Check
    end
    Find --> SM[SPL model]
```

Why this split:

- Finding the files is apart from using them, so the generator, the editor and the compare all find the feature model and the selection of a variant the same way.
- The check of a selection is apart from the generation, so every user of a selection gets the same defaults and the same dependency check.
- A platform with its own configuration system gets the selection handed over instead of a generated header.

| Inner block | Responsibility |
| --- | --- |
| Model and selection finder | Finds the feature model of the product, of a platform, and the selection file of the variant |
| Selection checker | Fills in the defaults and checks the dependencies of a selection against its feature model |
| Configuration generator | Writes the header file for the code, and the data and the page for the report |
| Platform selection hand-over | Gives the selection to a platform that configures itself, as a fragment of its own format |
| Editor launcher | Opens the editor on the feature model of a variant and saves the selection |
| Selection compare | Shows two selections, or the selections of all variants, side by side with their differences |

## Pipeline

```{arch} Pipeline
:id: ARCH_BB_PIPELINE
:realises: REQ_BUILD_USER_SELECTION, REQ_BUILD_ONE_COMMAND, REQ_PLATFORM_PIPELINE, REQ_PLATFORM_OWN_STEPS, REQ_REPORT_ARTIFACTS

Runs the steps a platform defines, in order, for one user selection. It loads each step by name, so a platform can bring its own steps, and it hands the results of one step to the next.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| User interface | The user selection to run | - |
| SPL model | The steps of the platform, and its tools and external repositories | - |
| Installers | The folder of each fetched repository | The tools and the external repositories of the platform |
| Feature configuration | A header file for the code, and data and a document for the report, or the selection in the format of the platform | Generate the feature configuration, hand the selection to a platform that configures itself, or open the editor |
| Build system generators | The generated build, and the files each component build makes for the report | The order to generate, with the feature configuration |
| Build runner | - | The generated build, the build target and the build type |
| Reports | - | The files for the report and the feature configuration |

### Inside

```{mermaid}
flowchart LR
    UI[User<br>interface] --> Run
    subgraph P[Pipeline]
        Run[Step<br>runner] --> Sched[Step<br>scheduler]
        Sched --> Select[Pipeline<br>selector]
        Run --> Ctx[Run<br>context]
        Run --> Reg[Result<br>exchange]
    end
    Select --> SM[SPL model]
    Run --> Steps[Installers, Feature configuration,<br>Build system generators,<br>Build runner, Reports]
```

Why this split:

- Choosing the pipeline, choosing the steps to run and running them are three jobs, so each can change without the others.
- Steps do not call each other. The step runner gives each step the run context and the results of the steps before it, and puts the results of the step into the result exchange. So a platform can add or replace a step without changing the others.

| Inner block | Responsibility |
| --- | --- |
| Pipeline selector | Takes the pipeline of the platform if it has one, else the pipeline of the project, with its included parts |
| Step scheduler | Decides which steps run: all of them, all up to a named step, or that step alone |
| Run context | Holds the user selection, the variant, the platform, the paths and the components of the variant for every step |
| Step runner | Loads each step by its name, runs the steps in order and skips a step whose inputs did not change |
| Result exchange | Carries the results of one step to the next: generated files, report files, fetched repositories and components |

## Installers

```{arch} Installers
:id: ARCH_BB_INSTALLERS
:realises: REQ_BUILD_ONE_COMMAND, REQ_COMPONENT_EXTERNAL, REQ_PLATFORM_TOOLS

The steps that install the tools of a platform and fetch external components, so one command works on a fresh checkout.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Pipeline | The tools and the external repositories of the platform | The folder of each fetched repository |

## Build system generators

```{arch} Build system generators
:id: ARCH_BB_GENERATORS
:realises: REQ_BUILD_SAME_COMMAND, REQ_NEW_PLATFORM_VARIANTS, REQ_NEW_PLATFORM_BUILD_SYSTEM, REQ_PLATFORM_BUILD, REQ_TEST_COMPONENT, REQ_TEST_INTEGRATION, REQ_TEST_VARIANT, REQ_TEST_FRAMEWORKS, REQ_TEST_VARIANT_CONFIGURATION, REQ_TEST_RUN_VARIANT, REQ_TEST_RUN_COMPONENT

Generate the build of one variant for one platform in the build system the platform names: the product itself, the tests of each component and of the variant, coverage and static analysis.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Pipeline | The order to generate, with the feature configuration | The generated build, and the files each component build makes for the report |
| SPL model | The components of the variant on this platform, with their sources, tests and include folders | - |

## Build runner

```{arch} Build runner
:id: ARCH_BB_BUILD_RUNNER
:realises: REQ_BUILD_TYPE, REQ_BUILD_OUTPUT, REQ_PLATFORM_BUILD, REQ_TEST_RUN_VARIANT, REQ_TEST_RUN_COMPONENT

The steps that configure and run the generated build for the selected build target and build type, and keep the output of each combination apart.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Pipeline | The generated build, the build target and the build type | - |
| Build folder | - | The build output, test results and coverage, in the folder of this combination |
| Reports | - | The test results and coverage, and the start of the report build |

## Reports

```{arch} Reports
:id: ARCH_BB_REPORTS
:realises: REQ_COMPONENT_REPORT, REQ_FEATURE_REPORT, REQ_REPORT_VARIANT, REQ_REPORT_COMPONENT_DOCUMENTATION, REQ_REPORT_FEATURE_CONFIGURATION, REQ_REPORT_ARTIFACTS, REQ_REPORT_TRACE_ELEMENTS, REQ_REPORT_TRACE_SCHEMA, REQ_REPORT_VARIANT_AGGREGATED, REQ_REPORT_PRODUCT_LINE, REQ_REPORT_PROJECT_PAGES, REQ_TEST_REPORT

Collect what each step produced (documentation, test results, coverage, analysis results, trace elements) and build the report of a component, of a variant and of the product line, with the pages a project adds. They check the trace elements against the schema of the project and report missing links.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| Pipeline | The files for the report and the feature configuration | - |
| SPL model | The components of the variant | - |
| Build runner | The test results and coverage, and the start of the report build | - |
| Reader of the report | - | The report of a component, of a variant and of the product line |

## Project information

```{arch} Project information
:id: ARCH_BB_PROJECT_INFORMATION
:realises: REQ_BUILD_INFORMATION

Gives the variants, platforms and build targets in a machine-readable form, so an IDE or a graphical user interface can offer them.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| SPL model | The variants, platforms and build targets | - |
| User interface, or an IDE | - | The variants, platforms and build targets, in a machine-readable form |

## User interface

```{arch} User interface
:id: ARCH_BB_USER_INTERFACE
:realises: REQ_BUILD_USER_SELECTION, REQ_BUILD_TYPE, REQ_BUILD_ONE_COMMAND, REQ_BUILD_SAME_COMMAND

The command line and the graphical user interface. Both only take the user selection and start one of the other blocks.
```

### Interfaces

| With | Gets from it | Gives to it |
| --- | --- | --- |
| User | A command, or the user selection in the graphical user interface | - |
| Parser | The error position in a file that does not fit the format | The project folder and its search settings |
| SPL model | An unknown variant or platform, by name | The user selection to check |
| Pipeline | - | The user selection to run |
| Feature configuration | The differences between the two selections | Two selections to compare |
| Project information | The variants, platforms and build targets, in a machine-readable form | - |

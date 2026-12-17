# Describe the product line in definition files

```{uc} Describe the product line in definition files
:id: UC_DEFINITION_FILES

A user describes the variants, platforms and components of the product line in files that are kept with the code, and wants to place and name these files freely.
```

## Definition files in any folder

```{req} Definition files in any folder
:id: REQ_DEFINITION_FILES_LOCATION
:satisfies: UC_DEFINITION_FILES

A definition file is found in any folder of the project.
```

A user keeps a definition file where it fits the project. No fixed folder layout is needed.

## Folders left out of the search

```{req} Folders left out of the search
:id: REQ_DEFINITION_FILES_EXCLUDE
:satisfies: UC_DEFINITION_FILES

A user can name folders in which no definition file is searched.
```

Some folders hold copies or third-party code. A user leaves them out, so their files are not taken as part of the product line.

## Name of the definition files

```{req} Name of the definition files
:id: REQ_DEFINITION_FILES_NAME
:satisfies: UC_DEFINITION_FILES

A user can set the file name by which the definition files are found.
```

A team uses the file name that matches its own naming rules.

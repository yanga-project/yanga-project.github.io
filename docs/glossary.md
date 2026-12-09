# Glossary

{.lede}
The terms of the process and the platform design, and the words to avoid for them.

## Activity

One unit of the development process: something a person or a system does, which takes work products and produces work products. Each activity has a stable ID of the form `ACT_<NAME>`.

_Avoid_: step (in yanga a step is a pipeline step), task, phase

## Work product

Something an activity produces or takes: a requirement, a feature selection, a built variant, a test report.

_Avoid_: artefact, deliverable, output

## Domain engineering

The activities that build and test what all variants share: the feature model, the components and their tests.

_Avoid_: core development

## Application engineering

The activities that derive one variant from the shared parts, then build, test and release it.

_Avoid_: product development, project work

## Variant

One product of the product line, defined by its feature selection.

_Avoid_: configuration, flavour, product instance

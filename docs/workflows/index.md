# Workflows

{.lede}
How a product is developed with a software product line, as activities in order. Each activity has a stable ID, so a product line can link to it from its own docs.

<div class="notes"><b>NOTES</b>
<ol>
<li>Application engineering derives one variant from the shared parts, then builds, tests and releases it.</li>
<li>Domain engineering, which builds the shared parts, follows in a later issue.</li>
</ol>
</div>

```{toctree}
:hidden:
application-engineering
```

## Application engineering

1. {need}`ACT_DERIVE_VARIANT`
2. {need}`ACT_BUILD_VARIANT`
3. {need}`ACT_TEST_VARIANT`
4. {need}`ACT_RELEASE_VARIANT`

The diagram and the work products of each activity are on the [application engineering](application-engineering.md) page.

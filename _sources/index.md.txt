# yanga-project

```{toctree}
:hidden:
process/index
platform/index
logbook
```

{.lede}
A software product line engineering platform. A team describes its product line once: the features, the variants, the components and the platforms. Every product is built from that description. Your product is a variant on the platform you ship it on. The same variant can be built for whichever platform the use case needs. The platform can be for a target hardware or a test environment on your host machine.

<!-- Swap diagram: one variant on top, the platforms below. The tabs under the variant fit the notches on top of every platform. -->
<svg class="diagram wide" viewBox="0 0 1080 290" role="img" aria-label="Swap diagram: one variant with its features, components and tests sits on a platform; Zephyr, AUTOSAR and Google Test platforms can be swapped under it; Zephyr and AUTOSAR each run on their hardware, Google Test on the host">
  <path class="box" d="M430 20 H650 V90 H626 V106 H602 V90 H577 V106 H504 V90 H479 V106 H455 V90 H430 Z"/><text x="446" y="48" font-size="14">Variant</text><text x="446" y="72" font-size="11" fill-opacity=".6">features · components · tests</text>
  <path class="pipe" d="M540 106 V130"/>
  <path class="pipe" stroke-dasharray="8 6" d="M280 130 H800 M280 130 V186 M540 130 V186 M800 130 V186"/>
  <text x="820" y="134" font-size="12">swap</text>
  <g>
    <path class="box" d="M170 170 H195 V186 H219 V170 H244 V186 H317 V170 H342 V186 H366 V170 H390 V266 H170 Z"/><text x="184" y="214" font-size="12">Zephyr</text><path class="pipe" style="stroke-width: var(--thin)" d="M170 230 H390"/><text x="184" y="253" font-size="11" fill-opacity=".6">Hardware</text>
    <path class="box" d="M430 170 H455 V186 H479 V170 H504 V186 H577 V170 H602 V186 H626 V170 H650 V266 H430 Z"/><text x="444" y="214" font-size="12">AUTOSAR</text><path class="pipe" style="stroke-width: var(--thin)" d="M430 230 H650"/><text x="444" y="253" font-size="11" fill-opacity=".6">Hardware</text>
    <path class="box" d="M690 170 H715 V186 H739 V170 H764 V186 H837 V170 H862 V186 H886 V170 H910 V266 H690 Z"/><text x="704" y="214" font-size="12">Google Test</text><path class="pipe" style="stroke-width: var(--thin)" d="M690 230 H910"/><text x="704" y="253" font-size="11" fill-opacity=".6">Host</text>
  </g>
</svg>

<!-- Same diagram, drawn top to bottom for narrow screens. -->
<svg class="diagram narrow" viewBox="0 0 360 430" role="img" aria-label="Swap diagram: one variant with its features, components and tests sits on a platform; Zephyr, AUTOSAR and Google Test platforms can be swapped under it; Zephyr and AUTOSAR each run on their hardware, Google Test on the host">
  <path class="box" d="M80 10 H320 V74 H293 V88 H267 V74 H240 V88 H161 V74 H133 V88 H107 V74 H80 Z"/><text x="94" y="36" font-size="14">Variant</text><text x="94" y="58" font-size="11" fill-opacity=".6">features · components · tests</text>
  <path class="pipe" stroke-dasharray="8 6" d="M80 42 H40 V354 M40 130 H80 M40 242 H80 M40 354 H80"/>
  <text x="46" y="100" font-size="12">swap</text>
  <g font-size="14">
    <path class="box" d="M80 104 H107 V118 H133 V104 H161 V118 H240 V104 H267 V118 H293 V104 H320 V188 H80 Z"/><text x="94" y="142">Zephyr</text><path class="pipe" style="stroke-width: var(--thin)" d="M80 156 H320"/><text x="94" y="177" font-size="11" fill-opacity=".6">Hardware</text>
    <path class="box" d="M80 216 H107 V230 H133 V216 H161 V230 H240 V216 H267 V230 H293 V216 H320 V300 H80 Z"/><text x="94" y="254">AUTOSAR</text><path class="pipe" style="stroke-width: var(--thin)" d="M80 268 H320"/><text x="94" y="289" font-size="11" fill-opacity=".6">Hardware</text>
    <path class="box" d="M80 328 H107 V342 H133 V328 H161 V342 H240 V328 H267 V342 H293 V328 H320 V412 H80 Z"/><text x="94" y="366">Google Test</text><path class="pipe" style="stroke-width: var(--thin)" d="M80 380 H320"/><text x="94" y="401" font-size="11" fill-opacity=".6">Host</text>
  </g>
</svg>

## How it works

A parser reads the features, the variants, the components and the platforms and creates the SPL model. The user selects a variant, a platform and a target. From the model and this selection, the build system generator generates the build. The build creates the artifacts and the reports.

<!-- Process diagram: a parser reads the features, variants, components and platforms and creates the SPL model; the model and the user selection of variant, platform and target go into the build system generator; the build creates the artifacts and reports. -->
<svg class="diagram wide" viewBox="0 0 1080 300" role="img" aria-label="Process diagram: a parser reads the features, variants, components and platforms and creates the SPL model; the model and the user selection of variant, platform and target go into the build system generator; the build creates the artifacts and reports">
  <g>
    <rect class="box" x="10" y="20" width="150" height="44"/><text x="22" y="47" font-size="13">features</text>
    <rect class="box" x="10" y="90" width="150" height="44"/><text x="22" y="117" font-size="13">variants</text>
    <rect class="box" x="10" y="160" width="150" height="44"/><text x="22" y="187" font-size="13">components</text>
    <rect class="box" x="10" y="230" width="150" height="44"/><text x="22" y="257" font-size="13">platforms</text>
  </g>
  <path class="pipe" d="M160 42 H185 M160 112 H185 M160 182 H185 M160 252 H185 M185 42 V252 M185 150 H210 M330 150 H370 M490 150 H540 M635 80 V120 M730 150 H780 M890 150 H910 M910 110 V190 M910 110 H930 M910 190 H930"/>
  <g>
    <rect class="box" x="210" y="120" width="120" height="60"/><text x="222" y="154" font-size="12">Parser</text>
    <rect class="box" x="370" y="120" width="120" height="60"/><text x="382" y="154" font-size="12">SPL Model</text>
    <rect class="box" x="540" y="20" width="190" height="60"/><text x="552" y="46" font-size="12">User Selection</text><text x="552" y="66" font-size="10" fill-opacity=".6">variant · platform · target</text>
    <rect class="box" x="540" y="120" width="190" height="60"/><text x="552" y="154" font-size="12">Build System Generator</text>
    <rect class="box" x="780" y="120" width="110" height="60"/><text x="792" y="154" font-size="12">Build</text>
  </g>
  <g font-size="12">
    <text x="940" y="114">artifacts</text>
    <text x="940" y="194">reports</text>
  </g>
</svg>

<!-- Same diagram, drawn top to bottom for narrow screens. -->
<svg class="diagram narrow" viewBox="0 0 360 650" role="img" aria-label="Process diagram: a parser reads the features, variants, components and platforms and creates the SPL model; the model and the user selection of variant, platform and target go into the build system generator; the build creates the artifacts and reports">
  <g font-size="13">
    <rect class="box" x="4" y="10" width="150" height="36"/><text x="14" y="33">features</text>
    <rect class="box" x="4" y="56" width="150" height="36"/><text x="14" y="79">variants</text>
    <rect class="box" x="4" y="102" width="150" height="36"/><text x="14" y="125">components</text>
    <rect class="box" x="4" y="148" width="150" height="36"/><text x="14" y="171">platforms</text>
  </g>
  <path class="pipe" d="M154 28 H180 M154 74 H180 M154 120 H180 M154 166 H180 M180 28 V220 M180 270 V300 M180 350 V440 M271 420 V440 M180 496 V526 M180 576 V596 M100 596 H260 M100 596 V612 M260 596 V612"/>
  <g font-size="14">
    <rect class="box" x="80" y="220" width="200" height="50"/><text x="96" y="250">Parser</text>
    <rect class="box" x="80" y="300" width="200" height="50"/><text x="96" y="330">SPL Model</text>
    <rect class="box" x="190" y="370" width="166" height="50"/><text x="200" y="391" font-size="13">User Selection</text><text x="200" y="409" font-size="11" fill-opacity=".6">variant · platform · target</text>
    <rect class="box" x="80" y="440" width="200" height="56"/><text x="96" y="473">Build System Generator</text>
    <rect class="box" x="80" y="526" width="200" height="50"/><text x="96" y="556">Build</text>
    <text x="72" y="632">artifacts</text>
    <text x="236" y="632">reports</text>
  </g>
</svg>

## Where to go

- [SPLE Process](process/index.md): how a team develops a product line.
- [SPLE Platform](platform/index.md): why and how this software product line engineering platform is designed.
- [SPLedY](https://yanga-project.github.io/spledy/): an example product line.

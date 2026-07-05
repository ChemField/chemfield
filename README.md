# ChemField

**An open-source stack for hydrometallurgy and leaching data** — signed composition
records, mass-balance validation, and (on the roadmap) leaching benchmarks and models
for an underserved corner of chemistry that commercial suites price out of reach of
most labs.

> Chemistry has always been organised around *fields*: the self-consistent **field**
> in electronic structure, the force **field** in simulation, the ligand **field** in
> coordination chemistry. ChemField adds one more: **field/1**, a signed record format
> in which a measured fact — an assay, a phase composition, a leaching yield — carries
> its own provenance (method, lab, author, source) and can be voted, disputed, and
> linked by any peer. The instrument is new; the epistemology is the one chemists
> already use.

## Install

```bash
pip install chemfield
```

```python
>>> import chemfield
>>> chemfield.is_closed({"SiO2": 60.2, "Al2O3": 20.0, "LOI": 20.0})
True
```

What ships today is deliberately small: `chemfield.massbalance` implements the
project's first hard rule — **a composition record must close to 100 wt% (dry basis,
with LOI/moisture/residual terms) before any derived quantity is computed from it.**

## Principles

1. **Hard fact boundaries** — a record states what was measured, by which method, by
   whom. Provenance databases (lithology, depth) are never assay sources.
2. **Mass-balance closure before derivation** — no enrichment factors, no models, no
   benchmarks on records that don't close.
3. **Signatures over reputation** — records are cryptographically signed; disputes are
   voted relations, not edit wars.

## Roadmap

Development runs as a reviewed, spec-driven queue — every open task, with acceptance
tests and boundaries, is on the live board: **[chemfield.github.io](https://chemfield.github.io)**.
Next up: composition-record I/O against the [openchem dataset](https://github.com/ChemField/openchem),
a leaching-yield benchmark set, and baseline models published to Hugging Face.

## Ecosystem

| | |
|---|---|
| [openchem](https://github.com/ChemField/openchem) | The ChemField composition dataset, aliases, and publication path |
| [closedchem](https://github.com/ChemField/closedchem) | Permissioned field with one-way OpenChem assimilation |
| [Knitweb field-kit](https://github.com/Knitweb/knitweb) | Renders the ChemField portal; defines the field/1 record format |

## Citing

Use the **"Cite this repository"** button on GitHub, or see [`CITATION.cff`](CITATION.cff).

## License

[Apache-2.0](LICENSE) © Edwin Hauwert. Published records in the dataset carry
CC-BY-4.0 with mandatory source attribution.

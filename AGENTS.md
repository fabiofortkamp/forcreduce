# ForcReduce: notes for coding agents

Read before working here:

- [`README.md`](README.md): what the project does and how it is built.
- [`GLOSSARY.md`](GLOSSARY.md): the domain vocabulary. Use these words in
  code, tests, docs and commit messages.
- [`docs/adr/`](docs/adr/): decisions already taken.

## Who writes what

Fábio writes the **domain code**: the Sciline providers and domain types,
the FORC distribution, the reduction over drawings, and their tests. Agents
do not write or rewrite that code, even when asked to "just fix it"; they
explain, review and suggest.

Agents may work on the **infrastructure**: the project template, the
data-fetch script, CI workflows, the documentation build and the
dependency files.

## Commands

- `tox`: tests
- `tox -e docs`: documentation
- `tox -e static`: pre-commit (ruff, codespell, actionlint, ...)
- `tox -e mypy`: type checks
- `tox -e deps`: regenerate the pinned `requirements/*.txt` after editing
  `pyproject.toml` or `requirements/*.in`

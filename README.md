# Document Cross Reference Resolver

**GOVIND AI LABS — Govind Singh Kushwah**

Resolve structured document anchor references and report missing targets, duplicate anchors and self-links.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Works on fictional structured sections and explicit reference IDs; does not parse PDF or infer references. Duplicate anchors are rejected.

## Research Context and Attribution

- [docling-project/docling](https://github.com/docling-project/docling) — register #20, reported license: MIT; research reference only.
- [Unstructured-IO/unstructured](https://github.com/Unstructured-IO/unstructured) — register #21, reported license: Apache-2.0; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.

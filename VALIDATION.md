# Validation — v0.2

## Current package

All eight skills passed the Codex skill validator. Interface YAML parsed successfully, and Markdown and gallery image links were checked. The eight gallery files match the final image URLs published on leartraka.com; source URLs and hashes are recorded in gallery/sources.json.

The standard-library installer was tested for a complete eight-skill installation, bundled helper references, dry runs without filesystem changes, refusing existing skills without partial installation, rollback without touching unrelated files, and documented destination selection.

Run the public checks from the repository root:

```sh
python3 -m unittest discover -s tests -v
```

## Local Blender checks

Development checks ran on Blender 5.2.3 LTS with Cycles CPU and AgX. Three example generators plus a procedural variation rendered locally, and all four saved files reopened. A separate independent scene trial and refinement produced verified 1200 × 900 output. The saved files and intermediate renders remain local; see [the trial summary](docs/evaluation.md) for results and limits.

The public scripts perform local geometry/material generation and rendering without network calls. The scene audit checks source data, not artistic quality. Existing use_nodes settings work on the tested version but emit future Blender 6.0 deprecation notices.

## Limits

This is an early release supported by one independent development trial, not a controlled A/B benchmark. Claude Code installation follows its documented skill layout; the full scene workflow was exercised in Codex, not independently in Claude Code. Animation, character rigging, fabrication, GPU performance, GLB round-trip and other Blender versions remain unvalidated. No paid services or external assets were used in the local Blender trials.

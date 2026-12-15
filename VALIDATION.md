# Validation — v0.2

## Current package

All eight skills passed the Codex skill validator. Interface YAML parsed successfully, and Markdown and gallery image links were checked. The eight gallery files match the final image URLs published on leartraka.com; source URLs and hashes are recorded in gallery/sources.json.

The standard-library installer was tested for a complete eight-skill installation, bundled helper references, dry runs without filesystem changes, refusing existing skills without partial installation, rollback without touching unrelated files, and documented destination selection.

Run the public checks from the repository root:

```sh
python3 -m unittest discover -s tests -v
```

## Agent compatibility

| Check | Codex | Claude Code |
| --- | --- | --- |
| Eight skills written by the installer | Verified | Verified in a clean project directory |
| Skill invocation and full Blender scene workflow | Exercised in the development trial | Not tested in the client |

The Claude Code installer check ran `install.py --agent claude --scope project` against a clean temporary directory and confirmed eight `SKILL.md` files under `.claude/skills/`. It did not start Claude Code or confirm that the client loaded a skill.

### What would count as a Claude Code end-to-end run?

1. Install the eight skills into a fresh project, open a new Claude Code session in that project and invoke `/3d-art-director`.
2. Use the [product brief](evaluations/briefs.md) or another fixed brief. Start from an empty scene and ask for a preview, visual review, targeted refinement, an editable `.blend` and a final PNG. Require the agent to record which specialist skills it used.
3. Verify that the preview and final are separate, inspect both images and reopen the final `.blend` to check its camera, materials and external dependencies.
4. Record the repository commit, Claude Code and Blender versions, model, brief and observed results. Report failures or manual interventions; a successful installer run is not a substitute.

## Local Blender checks

Development checks ran on Blender 5.2.3 LTS with Cycles CPU and AgX. Three example generators plus a procedural variation rendered locally, and all four saved files reopened. A separate independent scene trial and refinement produced verified 1200 × 900 output. The saved files and intermediate renders remain local; see [the trial summary](docs/evaluation.md) for results and limits.

The public scripts perform local geometry/material generation and rendering without network calls. The scene audit checks source data, not artistic quality. Existing use_nodes settings work on the tested version but emit future Blender 6.0 deprecation notices.

## Limits

This is an early release supported by one independent development trial, not a controlled A/B benchmark. Animation, character rigging, fabrication, GPU performance, GLB round-trip and other Blender versions remain unvalidated. No paid services or external assets were used in the local Blender trials.

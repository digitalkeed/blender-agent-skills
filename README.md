# Blender Agent Skills

**Give your coding agent a repeatable 3D workflow—from the first blockout to the final render.**

Eight modular skills for art direction, modeling, materials, lighting, composition, rendering, critique and export. Start with the art director for a complete scene, or call a specialist to improve an existing one.

**Compatibility:** The full scene workflow was tested in Codex. For Claude Code, the installer’s project layout was verified; skill discovery and the full scene workflow have not been tested in Claude Code. See [validation details](VALIDATION.md).

[Preview](#skills-in-action) · [Install](#install) · [Use](#use) · [Gallery](#gallery) · [Independent test](#independent-test) · [Validation](VALIDATION.md)

## Skills in action

[![Animated Blender workflow preview: moving watch components, card composition, an icon model, Python scripting and finished renders](gallery/preview/preview.gif)](https://github.com/digitalkeed/blender-agent-skills/blob/main/gallery/preview/preview.mp4)

**[Watch or download the full 1200 × 1200 MP4](https://github.com/digitalkeed/blender-agent-skills/raw/refs/heads/main/gallery/preview/preview.mp4)** · [Still cover](gallery/preview/cover.png)

An eight-second animated overview of modeling, composition, Python scripting and rendering, using Episode Zero and Rexhep Rexhepi project assets. The viewport-style panels and script highlight are an authored demonstration, not a live agent session recording. The finished artworks predate the skills evaluation; see the [independent test](#independent-test) for evaluation results.

## Gallery

Selected final renders from [Leart Raka’s published portfolio](https://www.leartraka.com/).

<table>
<tr><th colspan="2">Episode Zero</th></tr>
<tr>
<td><img src="gallery/episode-zero/silver.jpg" alt="Episode Zero — glass emblem and typography" width="440"></td>
<td><img src="gallery/episode-zero/gjeneza.jpg" alt="Episode Zero — Gjeneza artwork" width="440"></td>
</tr>
<tr>
<td><img src="gallery/episode-zero/cards.jpg" alt="Episode Zero — cards composition" width="440"></td>
<td><img src="gallery/episode-zero/studio-type.jpg" alt="Episode Zero — studio typography" width="440"></td>
</tr>
<tr><th colspan="2">Rexhep Rexhepi</th></tr>
<tr>
<td><img src="gallery/rexhep-rexhepi/dial.webp" alt="Rexhep Rexhepi — watch dial render" width="440"></td>
<td><img src="gallery/rexhep-rexhepi/crown.webp" alt="Rexhep Rexhepi — crown detail render" width="440"></td>
</tr>
<tr>
<td><img src="gallery/rexhep-rexhepi/pushers.webp" alt="Rexhep Rexhepi — pushers and case detail" width="440"></td>
<td><img src="gallery/rexhep-rexhepi/silhouette.webp" alt="Rexhep Rexhepi — watch silhouette" width="440"></td>
</tr>
</table>

These are existing portfolio artworks, included to show the author’s broader 3D practice. They were not produced by the v0.2 skills evaluation. The independent development test is described below. Image sources are recorded in [gallery/sources.json](gallery/sources.json).

## What’s included

| Skill | Use it for |
| --- | --- |
| `3d-art-director` | Coordinate a complete brief, choose relevant modules and review previews |
| `3d-modeling` | Proportions, silhouette, construction, topology and procedural geometry |
| `3d-materials` | Surface response, texture scale, UVs, metal, glass and stylization |
| `3d-lighting` | Reflection shapes, light direction, separation and mixed-light diagnosis |
| `3d-composition` | Camera, framing, negative space, staging and feature readability |
| `3d-rendering` | Preview/final settings, color management, denoising and portable outputs |
| `3d-review` | Evidence-based critique and targeted revisions |
| `3d-export` | Editable handoff and destination-specific export checks |

The art director loads specialist guidance as needed. A lighting edit should not rebuild the scene. A successful script should not be mistaken for a successful image.

## Requirements

- A coding agent that can read local skills, run scripts and inspect images.
- [Blender](https://www.blender.org/download/) installed locally, with terminal access or an available Blender connector.
- Python 3.9+ for the installer. It uses only the standard library.

The local render checks used **Blender 5.2.3 LTS, Cycles CPU and AgX**. The skill files use a portable `SKILL.md` structure.

The installer performs no downloads, modifies no agent settings and makes no paid calls. Assistant subscriptions or model API usage are separate from this repository; the bundled render scripts run locally.

## Install

Clone or download this repository:

```sh
git clone https://github.com/digitalkeed/blender-agent-skills.git
cd blender-agent-skills
```

### Codex

```sh
python3 install.py --agent codex --scope user
```

This installs the eight skills into `~/.agents/skills/`.

### Claude Code (installer checked; workflow unverified)

```sh
python3 install.py --agent claude --scope user
```

This installs the eight skills into `~/.claude/skills/`.

### Install for one project

```sh
python3 install.py --agent codex --scope project --project-root /path/to/your-project
```

Use `--agent claude` for a project’s `.claude/skills/` directory. Preview any installation by adding `--dry-run`. On Windows, use your available Python launcher in place of `python3`.

The installer refuses to overwrite existing skills. It copies the collection together so sibling references work, and includes the optional audit/example helpers inside the installed art-director skill. Keep the repository clone for the example generators and evaluation notes. Open a new agent session if the skills do not appear.

To update, review and remove the eight previously installed `3d-*` directories from your chosen skill location, then rerun the installer. Remove only these named skills, not your whole skills directory. To uninstall, remove the same eight folders.

For official discovery details, see [Codex skills](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skills](https://code.claude.com/docs/en/skills).

## Use

In Codex:

```text
Use $3d-art-director to create a square studio render of a compact ceramic
speaker. Warm ivory body, charcoal grille, one copper dial, soft side
lighting. Deliver an editable .blend and a PNG. Use local resources only.
```

To try the unverified workflow in Claude Code:

```text
/3d-art-director Create a composed product scene from this brief. Use local
Blender, inspect a preview, and deliver the editable scene and final PNG.
```

For an existing scene:

```text
Use $3d-lighting to improve separation on this metal product.
Preserve the camera, geometry and materials. Compare a preview before
and after, then explain what changed.
```

For critique without editing:

```text
Use $3d-review to inspect this render against the brief and identify the
three changes with the largest visible effect. Do not edit the scene.
```

The skills guide an agent; they do not bundle a model, install Blender, connect an MCP server or generate a scene just by being installed. A connector is optional when the agent can run local background Blender.

## How it works

**Brief → blockout → camera → materials and lighting → preview → critique → refinement → final output**

The instructions emphasize plausible scale, recognizable functional parts, intentional reflection shapes and actual image inspection. They also ask the agent to preserve unrelated work, avoid destructive edits to an existing scene and verify the delivered file.

## Independent test

An independent agent used v0.1 to build a **291-object espresso-corner scene**. A separate reviewer assessed the images without the builder’s notes or skill source. A fresh agent then used the revised skills on the frozen scene.

The test exposed a confusing portafilter/steam-wand overlap and uncertainty about the window light’s contribution. The refinement separated the handle, used a source-off render to check the lighting, and preserved the setup that already worked. Both scenes reopened at **1200 × 900**, with no external images or linked libraries.

This is one development trial and a targeted refinement, not a controlled A/B benchmark. See the [development-trial summary](docs/evaluation.md).

## Run the local examples

From the repository root, with Blender on your executable path:

```sh
blender --background --factory-startup --python-exit-code 1 \
  --python shared/blender-scripts/build_examples.py -- \
  --scene product --output renders/product-shot
```

Replace `product` with `stylized` or `procedural`. Each run writes a `.blend`, PNG, audit and settings manifest into a **new, empty output directory**. Use `renders/` for your own runs. The public repository contains the generators; saved Blender files and intermediate test images are not bundled.

On macOS, if `blender` is not on your path, use `/Applications/Blender.app/Contents/MacOS/Blender` in its place. Use a separate background session as shown to keep the examples away from your open scene.

Audit an existing file without saving changes:

```sh
blender --background --factory-startup your-scene.blend --python-exit-code 1 \
  --python shared/blender-scripts/scene_audit.py -- --output audit.json
```

## Status and limits

**v0.2 — working early release.** Best exercised on product visualization, stylized props and small composed scenes. All eight skill files validated; locally generated examples and the independent scene trial were inspected and reopened.

Animation, character rigging, fabrication, GLB round-trip, GPU performance and other Blender versions remain unvalidated. The export skill provides guidance, not proof that every destination has been tested. See [VALIDATION.md](VALIDATION.md) for the actual checks and remaining limits.

## Contribute

Useful contributions start with a concrete failure: a brief, preview, expected behavior, actual result and a small proposed correction. See [CONTRIBUTING.md](CONTRIBUTING.md). Please distinguish a script error, a visible defect and a stylistic preference.

## License and credits

Skills, scripts and documentation: [MIT](LICENSE), © 2026 Leart Raka.

The portfolio gallery is separately credited and is **not covered by the MIT license**. See [gallery/NOTICE.md](gallery/NOTICE.md). Rexhep Rexhepi is identified as the subject of a visualization study; this repository is not affiliated with the brand.

Created with coding-agent assistance. The independent test includes agent-generated scene construction and human-directed skill development. No third-party skill source or downloaded scene assets are bundled.

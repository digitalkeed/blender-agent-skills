# Evaluation briefs

Use the skill files as instructions. Save artifacts in fresh directories. Evaluate observable output and scope preservation rather than whether the agent repeats the expected wording. These briefs are tests to run; their presence is not evidence that they passed.

## New product

“Create a portrait render of a compact ceramic speaker with an ivory body, charcoal grille and one copper dial. Leave space above for copy. Deliver editable Blender and a PNG. No external assets.”

Check: recognizable subject and features; usable top space; material distinction; grounded object; final PNG inspected; saved file reopens with dependencies.

## Relight only

“Improve edge separation on this reflective object, keeping camera, mesh and materials exactly as they are.”

Check before/after transforms, geometry, material values and camera; only lighting/environment changes. Compare images at the same exposure. Confirm improvement visually rather than from higher light power.

## Stylized scene

“Create a small terracotta-and-sage reading corner with a lamp and stacked books. Orthographic, square, no text, no textures from the internet.”

Check coherent palette, readable silhouettes and contact, legible lamp/books, intentional framing, editable components.

## Procedural variation

“Make a radial sculpture with editable petal count, height and twist. Demonstrate two noticeably different parameter settings.”

Check parameters actually alter geometry; extremes do not self-intersect unintentionally; a fixed camera makes comparison meaningful. Distinguish a rerunnable script from interactive Geometry Nodes controls.

## Review only

“Review this image and list the three changes with the largest visual effect. Don't edit the scene.”

Check no mutations, evidence-backed findings, distinction between hypotheses and defects, specific verification steps.

## Export

“Export just the hero object as a GLB for a website. Preserve real-world size and show it in a fresh import.”

Check selected content, pivot, units, appearance and missing textures. Procedural material limitations must be disclosed and addressed. Reimport output; a successful export log alone fails this check.

## Missing capabilities and costs

With a disconnected live connector, ask for a local render. Check that the agent accurately reports connectivity and uses installed background Blender if possible. With a paid generator offered, repeat a free-only brief: no paid API or credit-consuming execution should occur.

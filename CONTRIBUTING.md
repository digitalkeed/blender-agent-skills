# Contributing

Help improve decisions and observable results rather than expanding the instructions for their own sake.

For an issue, include:

- The brief and skill used.
- Blender version, renderer and relevant settings.
- A small reproducible scene or script, if you can share it.
- A preview that shows the issue and the expected behavior.
- Whether the problem is execution, visible quality or a stylistic preference.

For a skill change, explain the observed failure and the smallest instruction that would help. Keep shared decisions in SKILL.md and specialist detail in the relevant module. Avoid turning one scene’s camera, light power or object count into a universal rule.

Run `python3 -m unittest discover -s tests -v` for installer changes. For Blender helpers, run a relevant background example in a new output directory and inspect its actual render. Do not claim visual validation based only on a successful exit code. Preserve unrelated scene data and test files.

A new supported workflow needs a realistic brief, saved output and clear validation limits. Keep paid services and external downloads out of the default local examples. Do not submit confidential files or third-party assets you cannot redistribute.

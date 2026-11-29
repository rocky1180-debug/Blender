# Claude Code for Blender

An editable desk lamp built with Blender Python. The example explores a simple workflow: describe a design change to Claude Code, review the change to the script, then run Blender locally to generate the model.

## Open the example

Open `desk_lamp.blend` in Blender. The base, upright, arm and shade are separate objects. Switch to Material Preview to see the forest-green enamel and brass.

## Rebuild it

Move the included `desk_lamp.blend` elsewhere first. From this directory, with Blender on your PATH, run:

```sh
blender --background --factory-startup --python-exit-code 1 --python desk_lamp.py
```

The script writes a fresh blend file next to itself and refuses to overwrite an existing model. Change `SHADE_RADIUS` to adjust the opening and `SHADE_HEIGHT` to adjust the depth. The arm attaches at the same height in both cases.

## Try a design change

Open this folder in Claude Code and use the prompt in `example-prompt.md`. Review the edit before rebuilding. This prototype uses a local script and requires no Blender add-on or API key to generate the included model.

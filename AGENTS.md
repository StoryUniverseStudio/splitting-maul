# Splitting maul: notes for AI agents

A ready-made head, a ready-made handle and a wedge, put together. This repository holds the layout, not the shapes. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Splitting maul - *.blend` | The finished splitting maul. The head and handle are linked from `axe-head` and `tool-handle`, and only the wedge is stored here |
| `Splitting maul.blend` | The same, with a modifier on each piece, for changing it |
| `source/axe.py` | The sizes, and how the pieces go together. **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs. **open** is needed to open the files, and **build** only to rebuild them. The versions are the exact ones used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Splitting maul - Standard.blend", link=False) as (src, dst):
    dst.collections = ["Splitting maul"]
bpy.context.scene.collection.children.link(dst.collections[0])
bpy.data.objects["Splitting maul"].location = (0, 0, 1)
```

- **Keep the folders** listed under `open` in `asset.json` beside this one, or it has no shape.

## What to rely on

- **Origin:** an empty with the collection's name, in the middle of the eye. The edge faces +X and the handle runs down -Z. Parent a hand or a rig to it.
- **Objects:** `Splitting maul, head`, `Splitting maul, handle` and `Splitting maul, wedge`. The head is in its own collection, `Splitting maul metal`, because the dirt looks for metal there.
- **Nothing is automatic between pieces.** There are no drivers, and changing the head doesn't change the handle. They fit because the numbers match: Eye length, Eye width and Eye point on both, and the head's Body height with the handle's Eye depth.
- **Materials** are set on the objects, not the meshes, in the light files.
- **The wedge overlaps the handle** on purpose. There's no slot modelled under it.

## Known traps

- **Meshes are found by name.** Renaming a ready-made piece in `axe-head` or `tool-handle` breaks these files.
- **`axe.py` repeats the settings** of the ready-made pieces, for `Splitting maul.blend`. The build compares the two and stops if they differ, so change both together.
- **The other axes use the same scripts.** Apart from the sizes in `axe.py`, a fix here probably belongs in them too: [felling-axe](https://github.com/StoryUniverseStudio/felling-axe), [bearded-axe](https://github.com/StoryUniverseStudio/bearded-axe), [broad-axe](https://github.com/StoryUniverseStudio/broad-axe), [hatchet](https://github.com/StoryUniverseStudio/hatchet), [broad-hatchet](https://github.com/StoryUniverseStudio/broad-hatchet).

## Change it

1. To change a shape, change it in `axe-head` or `tool-handle`, and match the sizes in `source/axe.py`.
2. Get every repository it needs with `asset_tool.py fetch splitting-maul --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It stops if the handle doesn't match the head.
4. Look at renders of all three levels, including the top of the head where the handle comes through.
5. Keep object and collection names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.

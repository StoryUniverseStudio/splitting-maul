# Splitting maul

A heavy, thick-headed maul for splitting firewood, for Blender, with a forged head and a hickory handle.

![Splitting maul](images/preview.jpg)

- **Light files:** each is under 1 MB, because the head and handle stay in their own repositories
- **Separate pieces:** the head, handle and wedge can each be selected, moved or swapped
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The shapes and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/splitting-maul
python3 asset-format/asset_tool.py fetch splitting-maul
```

Then link or append the **Splitting maul** collection from `Splitting maul.blend`. It has no scripts inside.

Move or turn it with the empty in the middle of the head. Made and tested in Blender 5.3. Older versions haven't been tested.

![The head, with hammer marks and a sharpened edge](images/head.jpg)

| Piece | Size |
|---|---|
| Head | 190 mm long, with a 75 mm edge |
| Handle | 90 cm, straight and thick |

## Changing it

Open `Splitting maul.blend`, select the head or handle, and change the settings in its modifier. [Axe head](https://github.com/StoryUniverseStudio/axe-head) and [Tool handle](https://github.com/StoryUniverseStudio/tool-handle) explain them all. Each piece stands alone, so nothing else moves when you change it.

- **A handle fits a head** when they share the same Eye length, Eye width and Eye point, and the handle's Eye depth equals the head's Body height.
- **Detail** is set on each piece. It starts at Standard.

![The top of the head, with the handle held in place by a wedge](images/wedge.jpg)

## What it's based on

A general shape, chosen by eye. It isn't a copy of a real maul, or of one period.

## What it's made from

| Piece | Repository |
|---|---|
| Head | [Axe head](https://github.com/StoryUniverseStudio/axe-head) |
| Handle | [Tool handle](https://github.com/StoryUniverseStudio/tool-handle) |
| Wedge | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board) |
| Dirt around the head | [Weathering](https://github.com/StoryUniverseStudio/weathering) |
| Materials | [Hickory wood](https://github.com/StoryUniverseStudio/wood-hickory), [Sharpened steel](https://github.com/StoryUniverseStudio/steel), [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Splitting maul.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch splitting-maul --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "splitting-maul/Splitting maul.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Splitting maul:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | About 184,000 |
| Standard | Normal shots | About 4,400 |
| Background | Filling a scene | About 410 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials are made from these, with their colours adjusted.

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Handle | Wood 095 | [ambientCG](https://ambientcg.com/a/Wood095) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-095) | [8K JPG](https://ambientcg.com/get?file=Wood095_8K-JPG.zip) |
| Ends of the handle and wedge | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Cutting edge | Metal 009 | [ambientCG](https://ambientcg.com/a/Metal009) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-009) | [8K JPG](https://ambientcg.com/get?file=Metal009_8K-JPG.zip) |
| Head | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Wedge | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Splitting maul.json`, instead of its own scripts. Ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.1.1. It looks and works the same
- **1.1.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.1.0:** the head is less square. Its corners, back and blade tips are rounded or bevelled, using Axe head 1.1.0
- **1.0.0:** first version

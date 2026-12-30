# Splitting maul: notes for AI agents

A head, a handle and a wedge, put together. This repository holds the layout, not the shapes. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Splitting maul.json` | The recipe: every setting, part and position. **This is the master** |
| `Splitting maul.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Origin:** an empty with the collection's name, in the middle of the eye. The edge faces +X and the handle runs down -Z. Parent a hand or a rig to it.
- **Objects:** `Splitting maul, head`, `Splitting maul, handle` and `Splitting maul, wedge`. The head is in its own collection, `Splitting maul metal`, because the dirt looks for metal there.
- **Nothing is automatic between pieces.** There are no drivers, and changing the head doesn't change the handle. They fit because the numbers match: Eye length, Eye width and Eye point on both, and the head's Body height with the handle's Eye depth.
- **The wedge overlaps the handle** on purpose. There's no slot modelled under it.

## Known traps

- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Splitting maul.json`, then follow the shared guide. Check that the handle still fits the head, including where it comes through the top.

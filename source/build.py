"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: axe-head, forged-iron, steel, tool-handle, weathering, wood-hickory, wood-oak and wooden-board.
Change the sizes in axe.py. Don't edit the .blend files by hand.
"""
import bpy, bmesh, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import axe as model
BESIDE = os.path.dirname(os.path.dirname(HERE)); GAP = .34


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Clone its repository into a folder beside this one.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; s.unit_settings.length_unit = 'MILLIMETERS'; return s


def materials(textures):   # linked, so the pictures are only stored once
    m = load('wood-hickory/Hickory wood' + textures, 'materials', ['Hickory', 'Hickory end grain'], True) | load('wood-oak/Oak wood' + textures, 'materials', ['Oak', 'Oak end grain'], True)
    m |= load('forged-iron/Forged iron' + textures, 'materials', ['Forged iron'], True) | load('steel/Sharpened steel' + textures, 'materials', ['Sharpened steel'], True)
    return {'head': {'Metal': m['Forged iron'], 'Edge metal': m['Sharpened steel']}, 'handle': {'Wood': m['Hickory'], 'End grain': m['Hickory end grain']}, 'wedge': {'Wood': m['Oak'], 'End grain': m['Oak end grain']}}


def save(name): bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def shape(o): dg = bpy.context.evaluated_depsgraph_get(); return bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)


GROUPS = {'head': ('axe-head/Axe head', 'Axe head'), 'handle': ('tool-handle/Tool handle', 'Tool handle'), 'wedge': ('wooden-board/Wooden board', 'Wooden board')}
# ---- the adjustable axes: every piece keeps its own modifier
s = fresh(); mats = materials(''); parts = {p: load(f, 'node_groups', [n], False)[n] for p, (f, n) in GROUPS.items()}; dirt = load('weathering/Weathering', 'node_groups', ['Contact grime'], False)['Contact grime']; same = {}
for g in bpy.data.node_groups:
    if g.asset_data: g.asset_clear()
for i, (kind, (head, hs, handle, gs)) in enumerate(model.TYPES.items()):
    if any(hs[k] != gs[k] for k in ('Eye_length', 'Eye_width', 'Eye_point')) or hs['Body_height'] != gs['Eye_depth']: sys.exit(f'{kind}: the handle does not match the hole in the head')
    col, made, dirty = model.place(kind, s, i * GAP, {p: bpy.data.meshes.new(f'{kind}, {p}') for p in GROUPS}, dirt); col.asset_mark()
    for p, k in (('head', hs), ('handle', gs), ('wedge', model.wedge(kind))): model.modifier(made[p], parts[p], Detail='Hero', **{n.replace(' ', '_'): m for n, m in mats[p].items()}, **k)
    bpy.context.view_layer.update()
    for p, n in (('head', head), ('handle', handle)): me = shape(made[p]); same[kind, p] = [v.co.copy() for v in me.vertices]; bpy.data.meshes.remove(me)
    for p in GROUPS: model.setting(made[p].modifiers[0], Detail='Standard')
    dirty()
for m in [m for m in bpy.data.materials if not m.library]: bpy.data.materials.remove(m)
save(model.NAME)
# ---- the light ones: the shapes stay in axe-head and tool-handle
for level, textures in (('Hero', ''), ('Standard', ' - 4K'), ('Background', ' - 1K')):
    s = fresh(); mats = materials(textures); T = model.TYPES; heads = load(f'axe-head/Axe head - {level}', 'meshes', sorted({t[0] for t in T.values()}), True); handles = load(f'tool-handle/Tool handle - {level}', 'meshes', sorted({t[2] for t in T.values()}), True)
    dirt = load('weathering/Weathering', 'node_groups', ['Contact grime'], True)['Contact grime'] if level != 'Background' else None; board = load('wooden-board/Wooden board', 'node_groups', ['Wooden board'], False)['Wooden board']; wedges = {}; count = 0
    for i, (kind, (head, hs, handle, gs)) in enumerate(T.items()):
        size = hs['Eye_length']
        if size not in wedges:
            o = bpy.data.objects.new('w', bpy.data.meshes.new('w')); s.collection.objects.link(o); model.modifier(o, board, Detail=level, **{n.replace(' ', '_'): m for n, m in mats['wedge'].items()}, **model.wedge(kind)); bpy.context.view_layer.update(); me = shape(o); bpy.data.objects.remove(o); me.name = f'Wedge {round(size * 1000)}'
            kept = [n for n, m in enumerate(me.materials) if m]; ms = [me.materials[n] for n in kept]; index = [kept.index(p.material_index) for p in me.polygons]; me.materials.clear(); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index', index)
            bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); bm.free(); wedges[size] = me
            if gaps: sys.exit(f'The wedge for {kind} has gaps')
        shapes = {'head': heads[head], 'handle': handles[handle], 'wedge': wedges[size]}
        if level == 'Hero':
            for p in ('head', 'handle'):
                a, b = same[kind, p], [v.co for v in shapes[p].vertices]
                if len(a) != len(b) or max((x - y).length for x, y in zip(a, b)) > 1e-5: sys.exit(f'{kind}: the {p} settings in axe.py differ from the ready-made {shapes[p].name}')
        col, made, dirty = model.place(kind, s, i * GAP, shapes, dirt); dirty(); col.asset_mark()
        for p in ('head', 'handle'):
            for slot, m in zip(made[p].material_slots, list(made[p].data.materials)): slot.link = 'OBJECT'; slot.material = mats[p][m.name]
        n = sum(len(m.polygons) for m in shapes.values()); print('TYPE', level, kind, n, 'faces')
    for g in [g for g in bpy.data.node_groups if not g.library]: bpy.data.node_groups.remove(g)
    bpy.data.orphans_purge(do_recursive=True); own = [m.name for m in bpy.data.meshes if not m.library and not m.name.startswith('Wedge')] + [m.name for m in bpy.data.materials if not m.library]
    if own: sys.exit(f'{level} has its own shapes or materials: {own}')
    save(model.NAME + ' - ' + level)

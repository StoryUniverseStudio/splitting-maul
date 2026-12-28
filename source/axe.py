"""The axe itself, and how its head, handle and wedge go together. Imported by build.py.

Nothing here depends on anything else at run time: each piece has its own plain settings. A handle fits because its eye sizes are the same numbers as the head's.
"""
import bpy, math

NAME = 'Splitting maul'; BIG = dict(Eye_length=.046, Eye_width=.019, Eye_point=.3)
# type: (ready-made head, its settings, ready-made handle, its settings). The settings repeat the ready-made ones, and build.py stops if they differ
TYPES = {
    'Splitting maul': ('Splitting maul 190', dict(Seed=4, Length=.19, Edge_width=.075, Body_height=.07, Beard=0., Edge_curve=.007, Cheeks=.8, Poll_length=.05, Poll_thickness=.05, Wall=.016, Bevel=.02, Bevel_thickness=.014, Corner_radius=.0075, Corner_bevel=.8, Back_rounding=.004, Blade_corners=.005, Crown=.6, **BIG), 'Maul handle 900', dict(Seed=9, Length=.9, Grip_width=.039, Grip_thickness=.029, Eye_depth=.07, Shoulder=.14, **BIG)),
}


def setting(md, **k):
    ids = {s.name: s.identifier for s in md.node_group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v


def modifier(o, group, **k): md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; setting(md, **k); return md


def place(kind, scene, x, shapes, dirt):
    """Puts one axe together. shapes: the head, handle and wedge meshes. dirt: the Contact grime group, or None."""
    col = bpy.data.collections.new(kind); scene.collection.children.link(col); metal = bpy.data.collections.new(kind + ' metal'); col.children.link(metal)
    grip = bpy.data.objects.new(kind, None); grip.empty_display_type = 'CUBE'; grip.empty_display_size = .03; grip.location.x = x; col.objects.link(grip); made = {}
    for part, me in shapes.items():
        o = bpy.data.objects.new(f'{kind}, {part}', me); (metal if part == 'head' else col).objects.link(o); o.parent = grip; made[part] = o
    made['wedge'].location = (-.001, 0, TYPES[kind][1]['Body_height'] / 2 - .0098); made['wedge'].rotation_euler = (math.pi / 2, math.pi / 2, 0)

    def dirty():   # last, so it lands on the finished shape
        if dirt:
            for p in ('handle', 'wedge'): modifier(made[p], dirt, Ironwork=metal, Up_from=grip, Stain_length=.02, Grime_reach=.0025, Edge_dirt=0.)
    return col, made, dirty


def wedge(kind):
    e = TYPES[kind][1]['Eye_length']; return dict(Length=.03, Width=round(e - .0075, 4), Thickness=.0045 if e > .04 else .0034, Seed=4, Knocks=.6, Edge_wear=.8, Cracks=0., Warp=0.)

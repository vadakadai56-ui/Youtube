# Test shot: the forma junction set with Quaternius people. Run: ~/.dustlight-venv/bin/python stories/junction-test/test_shot.py
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "pipeline"))
from scene import *            # noqa
from characters import person, pose
import bpy

sc = reset("EEVEE")
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
sc.eevee.taa_render_samples = 32
bpy.ops.import_scene.gltf(filepath=os.path.join(os.path.dirname(__file__), "..", "..", "assets", "sets", "junction", "junction.glb"))

w = sc.world.node_tree.nodes["Background"]; w.inputs[0].default_value = (0.55, 0.72, 0.95, 1); w.inputs[1].default_value = 1.2
light("SUN", (0, 0, 20), 4.0, col=(1, 0.93, 0.8), rot=(math.radians(50), 0, math.radians(30)))

FLOOR = 0.15                                                       # tea shop floor slab
seller = person("M_Worker", loc=(0.3, -0.45, FLOOR), rot=0, h=1.0, action="Idle")                 # Babu, behind the counter
buyer = person("M_Casual_2", loc=(-0.7, -1.75, 0), rot=math.pi, h=1.0, action="Interact", offset=0.4)   # Sanju, at the counter
bench = person("W_Casual", loc=(-0.4, -2.45, 0), rot=0, h=0.95, action="Idle", offset=1.1)         # Meera, on the bench
pose(bench, "sit", seat=0.5)

camera((2.6, -5.2, 1.55), (-0.3, -1.4, 1.15), lens=26)
sc.frame_set(20)
out = os.path.join(os.path.dirname(__file__), "test_shot.png")
render(out); print("wrote", out)

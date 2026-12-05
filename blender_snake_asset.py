"""在 Blender 4.x 執行此腳本，可產生可匯出的低多邊形蛇頭資產。"""
import bpy
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
def ico(name, loc, scale, color):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    m=bpy.data.materials.new(name+'Material'); m.diffuse_color=(*color,1); m.metallic=.25; m.roughness=.3; o.data.materials.append(m)
    return o
for i in range(5):
    ico('SnakeSegment_%02d'%i, (-i*1.05,0,0), (.48,.48,.48), (0.18,0.88,0.70) if i else (0.55,1.0,0.85))
ico('EnergyFood',(2,0,0),(.42,.42,.42),(1.0,.5,.12))
bpy.ops.wm.save_as_mainfile(filepath='snake_assets.blend')
# 可在 Blender 中取消下一行註解來匯出給 Three.js：
# bpy.ops.export_scene.gltf(filepath='snake_assets.glb', export_format='GLB')

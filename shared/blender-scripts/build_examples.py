"""Create isolated, locally rendered Blender examples. Use --background --factory-startup."""
import argparse
import importlib.util
import json
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector


def aim(obj, target):
    obj.rotation_euler = (Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()


def material(name, color, metallic=0., roughness=.4):
    mat=bpy.data.materials.new(name); mat.use_nodes=True
    node=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    node.inputs['Base Color'].default_value=(*color,1)
    node.inputs['Metallic'].default_value=metallic
    node.inputs['Roughness'].default_value=roughness
    return mat


def move_to_scene(obj, scene):
    for collection in list(obj.users_collection):
        collection.objects.unlink(obj)
    scene.collection.objects.link(obj)
    return obj


def cube(scene,name,position,dimensions,mat,bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=position)
    obj=move_to_scene(bpy.context.object,scene); obj.name=name
    obj.dimensions=dimensions
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    obj.data.materials.append(mat)
    if bevel:
        mod=obj.modifiers.new('Edge radius','BEVEL'); mod.width=bevel; mod.segments=4
        obj.modifiers.new('Surface normals','WEIGHTED_NORMAL')
    return obj


def cylinder(scene,name,position,radius,depth,mat,vertices=64):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=position)
    obj=move_to_scene(bpy.context.object,scene); obj.name=name; obj.data.materials.append(mat)
    bevel=obj.modifiers.new('Rim radius','BEVEL'); bevel.width=min(.025,depth*.12); bevel.segments=3
    for poly in obj.data.polygons:
        poly.use_smooth=len(poly.vertices)==4
    obj.modifiers.new('Surface normals','WEIGHTED_NORMAL')
    return obj


def light(scene,name,position,power,size,target,color=(1,1,1)):
    data=bpy.data.lights.new(name,'AREA'); data.energy=power; data.shape='DISK'; data.size=size; data.color=color
    obj=bpy.data.objects.new(name,data); scene.collection.objects.link(obj); obj.location=position; aim(obj,target)
    return obj


def setup(kind,resolution):
    scene=bpy.data.scenes.new('Studio '+kind)
    bpy.context.window.scene=scene
    try:
        scene.render.engine='CYCLES'
    except TypeError as exc:
        raise RuntimeError('This example requires local Cycles; no renderer substituted') from exc
    scene.cycles.device='CPU'; scene.cycles.samples=32; scene.cycles.use_denoising=True
    scene.render.resolution_x=resolution; scene.render.resolution_y=resolution
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGBA'
    try:
        scene.view_settings.view_transform='AgX'
    except TypeError:
        print('NOTE: AgX unavailable; retaining',scene.view_settings.view_transform)
    scene.world=bpy.data.worlds.new('Studio environment'); scene.world.use_nodes=True
    node=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
    node.inputs['Color'].default_value=(.22,.25,.3,1); node.inputs['Strength'].default_value=.18
    data=bpy.data.cameras.new('Presentation camera'); cam=bpy.data.objects.new('Presentation camera',data)
    scene.collection.objects.link(cam); scene.camera=cam
    cam.location=(3.2,-4.6,3.1); data.type='ORTHO'; data.ortho_scale=4.25
    aim(cam,(0,0,.8))
    return scene


def product(scene):
    cream=material('Warm porcelain',(.68,.60,.46),roughness=.24)
    dark=material('Charcoal grille',(.025,.031,.035),roughness=.6)
    copper=material('Brushed copper',(.52,.23,.1),metallic=1,roughness=.28)
    cube(scene,'Ceramic speaker body',(0,0,.94),(1.45,.72,1.8),cream,.14)
    cube(scene,'Recessed grille',(0,-.373,.91),(1.15,.045,1.22),dark,.075)
    # Explicit perforation grid at physical scale; all geometry remains editable.
    for row in range(10):
        for col in range(9):
            hole=cylinder(scene,f'Grille inset {row:02}-{col:02}',(-.46+col*.115,-.405,.43+row*.105),.019,.009,copper,12)
            hole.rotation_euler.x=math.pi/2
    dial=cylinder(scene,'Copper volume dial',(.42,-.4,1.62),.09,.075,copper)
    dial.rotation_euler.x=math.pi/2
    for x in (-.46,.46):
        cube(scene,'Rubber foot',(x,0,.025),(.23,.4,.05),dark,.018)
    return dict(description='Ceramic speaker with copper perforation accents and dial',parameters={})


def stylized(scene):
    terra=material('Terracotta',(.52,.19,.1),roughness=.7)
    sage=material('Sage',(.24,.38,.28),roughness=.65)
    ivory=material('Paper',(.8,.73,.55),roughness=.8)
    ink=material('Lamp graphite',(.035,.052,.06),metallic=.45,roughness=.32)
    gold=material('Lamp shade',(.75,.42,.08),metallic=.15,roughness=.4)
    cube(scene,'Reading nook plinth',(0,0,.1),(2.8,2.3,.2),terra,.06)
    cube(scene,'Back wall',(0,1.04,1.25),(2.8,.12,2.3),sage,.025)
    for i,(mat,w,d) in enumerate([(ivory,.95,.7),(sage,.85,.65),(ivory,.9,.7)]):
        book=cube(scene,f'Book {i+1} pages',(-.48,-.12,.28+i*.18),(w-.04,d-.035,.12),ivory,.012)
        angle=(-.1,.08,-.04)[i]
        book.rotation_euler.z=angle
        for dz in (-.07,.07):
            cover=cube(scene,f'Book {i+1} cover',(-.48,-.12,.28+i*.18+dz),(w,d,.025),mat,.01)
            cover.rotation_euler.z=angle
    cylinder(scene,'Lamp base',(.63,.16,.26),.32,.12,ink)
    cylinder(scene,'Lamp stem',(.63,.16,.93),.035,1.3,ink)
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.42,radius2=.2,depth=.4,location=(.63,.16,1.56))
    shade=move_to_scene(bpy.context.object,scene); shade.name='Sculptural lamp shade'; shade.data.materials.append(gold)
    bevel=shade.modifiers.new('Soft shade edge','BEVEL'); bevel.width=.02; bevel.segments=3
    scene.camera.data.ortho_scale=4.6; aim(scene.camera,(0,0,.93))
    return dict(description='Stylized reading nook with stacked books and sculptural lamp',parameters={})


def procedural(scene,count,height,twist):
    bronze=material('Satin bronze',(.36,.19,.065),metallic=1,roughness=.3)
    stone=material('Dark stone',(.045,.058,.055),roughness=.65)
    cylinder(scene,'Sculpture base',(0,0,.12),.8,.24,stone)
    for i in range(count):
        angle=math.tau*i/count
        curve=bpy.data.curves.new(f'Petal profile {i:02}','CURVE'); curve.dimensions='3D'; curve.bevel_depth=.035; curve.bevel_resolution=4; curve.use_fill_caps=True
        spline=curve.splines.new('POLY'); steps=48; spline.points.add(steps)
        for j,p in enumerate(spline.points):
            t=j/steps; r=.15+.57*math.sin(math.pi*t)
            theta=angle+twist*t
            p.co=(r*math.cos(theta),r*math.sin(theta),.25+height*t,1)
        obj=bpy.data.objects.new(f'Bronze petal {i:02}',curve); scene.collection.objects.link(obj); curve.materials.append(bronze)
    scene.camera.data.ortho_scale=max(3.6,height*1.65); aim(scene.camera,(0,0,height*.5+.2))
    return dict(description='Parametric radial bronze sculpture',parameters=dict(count=count,height=height,twist=twist),
                editing='Parameters are CLI inputs in this rerunnable generator; not Geometry Nodes controls.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene',choices=['product','stylized','procedural'],required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--resolution',type=int,default=640)
    parser.add_argument('--count',type=int,default=18)
    parser.add_argument('--height',type=float,default=1.8)
    parser.add_argument('--twist',type=float,default=1.3)
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    if not 64<=args.resolution<=4096: parser.error('resolution must be 64..4096')
    if not 3<=args.count<=128: parser.error('count must be 3..128')
    if not math.isfinite(args.height) or not .2<=args.height<=5: parser.error('height must be .2..5')
    if not math.isfinite(args.twist) or abs(args.twist)>math.tau: parser.error('twist must be finite and within +/- 2pi')
    out=args.output.resolve()
    if out.exists() and any(out.iterdir()): parser.error('output directory is occupied; choose a new path')
    out.mkdir(parents=True,exist_ok=True)
    scene=setup(args.scene,args.resolution)
    metadata=product(scene) if args.scene=='product' else stylized(scene) if args.scene=='stylized' else procedural(scene,args.count,args.height,args.twist)
    floor=material('Backdrop',(.12,.16,.18) if args.scene!='stylized' else (.5,.43,.33),roughness=.85)
    cube(scene,'Ground',(0,0,-.12),(200,200,.2),floor,0)
    light(scene,'Large warm key',(-3,-4,5),500,3,(0,0,.7),(1,.86,.69))
    light(scene,'Cool edge',(2.5,1.8,3.4),650,2,(0,0,1),(.72,.85,1))
    light(scene,'Soft front fill',(1,-3,2.5),100,2,(0,0,.8))
    scene.render.filepath='//render.png'
    scene['studio_parameters']=json.dumps(metadata)
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'))
    bpy.ops.render.render(write_still=True,scene=scene.name)
    spec=importlib.util.spec_from_file_location('studio_audit',Path(__file__).with_name('scene_audit.py'))
    audit=importlib.util.module_from_spec(spec); spec.loader.exec_module(audit)
    result=audit.audit_scene(scene)
    (out/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
    metadata.update(blender=bpy.app.version_string,engine=scene.render.engine,device=scene.cycles.device,
                    samples=scene.cycles.samples,resolution=args.resolution,view_transform=scene.view_settings.view_transform,
                    assets='All geometry and materials generated locally; no external assets.',
                    generator=str(Path(__file__).name),visual_review='Pending image inspection')
    (out/'manifest.json').write_text(json.dumps(metadata,indent=2)+'\n')
    print('STUDIO_EXAMPLE_COMPLETE',out)


if __name__=='__main__': main()

import bpy,sys,math,random,numpy as np,cv2
from mathutils import Vector,Matrix
RES=int(sys.argv[1]); SPP=int(sys.argv[2])
cx,cy=1114,826
img=np.float32([(3,1800),(2262,1800),(1784,958),(299,1005)])
best=None
for dep in np.arange(0.22,0.31,0.005):
  obj=np.float32([(-.18,0,0),(.18,0,0),(.18,dep,0),(-.18,dep,0)])
  for f in range(1300,4200,50):
    K=np.float32([[f,0,cx],[0,f,cy],[0,0,1]])
    ok,r,t=cv2.solvePnP(obj,img,K,None,flags=cv2.SOLVEPNP_IPPE)
    e=np.abs(cv2.projectPoints(obj,r,t,K,None)[0][:,0]-img).mean()+abs(dep-0.262)*120
    if best is None or e<best[0]: best=(e,f,dep,r,t)
e,f,dep,r,t=best
R=cv2.Rodrigues(r)[0]; C=-R.T@t[:,0]
print('fit err %.1f f %d depth %.3f cam'%(e,f,dep),C.round(3))
def ray(u,v): return R.T@np.array([(u-cx)/f,(v-cy)/f,1.0])
def on_z(u,v,z): d=ray(u,v); k=(z-C[2])/d[2]; return Vector(C+k*d)
def on_plane(u,v,p0,n): d=ray(u,v); k=np.dot(p0-C,n)/np.dot(d,n); return Vector(C+k*d)
DZ=-0.009
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def mat(name,col,rough=.5,metal=0.0):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    return m
def lin(c): return tuple((x/255)**2.2 for x in c)
def add(o,m,smooth=False):
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
def box(loc,size,m,rz=0,bev=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object
    o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.rotation_euler.z=rz
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=3
    return add(o,m)
def cyl(loc,rad,h,m,verts=64,bev=0.003):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=rad,depth=h,location=loc); o=bpy.context.object
    add(o,m)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=4
    bpy.ops.object.shade_auto_smooth()
    return o
wood=bpy.data.materials.new('oak'); wood.use_nodes=True; nt=wood.node_tree; N=nt.nodes; L=nt.links
b=N['Principled BSDF']
tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.2,38,1)
no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=9; no.inputs['Roughness'].default_value=.68; no.inputs['Distortion'].default_value=1.4
rp=N.new('ShaderNodeValToRGB'); E=rp.color_ramp.elements
E[0].position=.30; E[0].color=(*lin((132,94,60)),1); E[1].position=.72; E[1].color=(*lin((196,158,116)),1)
x=rp.color_ramp.elements.new(.5); x.color=(*lin((174,133,92)),1)
L.new(tc.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs['Vector'],no.inputs['Vector']); L.new(no.outputs['Fac'],rp.inputs['Fac']); L.new(rp.outputs['Color'],b.inputs['Base Color'])
bm=N.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.15; bm.inputs['Distance'].default_value=.002
L.new(no.outputs['Fac'],bm.inputs['Height']); L.new(bm.outputs['Normal'],b.inputs['Normal']); b.inputs['Roughness'].default_value=.42
far=on_z(1100,-120,DZ).y
print('far edge y',far)
box((0,(far-0.6)/2,DZ-0.02),(2.4,far+0.6,0.04),wood,bev=.004)
box((0,far+0.55,0.2),(5,0.04,3),mat('wall',lin((214,204,190)),.9))
white=mat('frame',lin((238,236,232)),.5)
glow=bpy.data.materials.new('sky'); glow.use_nodes=True
pb=glow.node_tree.nodes['Principled BSDF']; pb.inputs['Emission Color'].default_value=(.85,.92,1,1); pb.inputs['Emission Strength'].default_value=1.6
def behind(u,v): return on_plane(u,v,np.array([0,far+0.52,0]),np.array([0,1.0,0]))
w=behind(-120,-560); box((w.x,w.y,w.z),(0.42,0.01,0.7),glow)
for dx in (-.215,0,.215): box((w.x+dx,w.y-.012,w.z),(0.022,0.012,0.72),white)
for dz in (-.355,-.02,.355): box((w.x,w.y-.012,w.z+dz),(0.45,0.012,0.022),white)
sh=behind(2350,-480)
box((sh.x,sh.y-.06,sh.z-.09),(0.5,0.14,0.025),mat('shelf',lin((120,86,58)),.5))
for i,c in enumerate([(32,48,78),(205,196,180),(120,66,50),(70,82,70)]):
    box((sh.x-.12+i*.036,sh.y-.06,sh.z-.09+.012+.07-i%2*.008),(0.03,0.1,0.14-i%2*.016),mat('bk%d'%i,lin(c),.7),bev=.002)
def lathe(prof,loc,m,n=72):
    V=[];F=[]; k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        V+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1): F.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); o=bpy.data.objects.new('l',me); S.collection.objects.link(o); o.location=loc
    return add(o,m,True)
p=on_z(-60,1085,DZ)
cer=mat('ceramic',lin((236,232,224)),.22)
lathe([(0,.004),(.040,.004),(.062,.013),(.060,.016),(.040,.009),(0,.009)],p,cer)
lathe([(0,.009),(.030,.009),(.038,.016),(.041,.098),(.0395,.101),(.0375,.098),(.0345,.02),(0,.018)],p,cer)
cyl((p.x,p.y,p.z+.086),.0368,.002,mat('coffee',lin((74,44,24)),.12),bev=0)
bpy.ops.mesh.primitive_torus_add(major_radius=.024,minor_radius=.0065,location=(p.x-.047,p.y,p.z+.056),rotation=(math.pi/2,0,0))
add(bpy.context.object,cer,True)
n=on_z(2400,1120,DZ); rz=math.radians(-12)
box((n.x,n.y,DZ+.009),(.135,.19,.016),mat('pages',lin((236,228,208)),.8),rz,.001)
leather=mat('leather',lin((30,44,70)),.45)
box((n.x,n.y,DZ+.019),(.142,.198,.004),leather,rz,.0015); box((n.x,n.y,DZ+.0015),(.142,.198,.003),leather,rz,.001)
box((n.x+.04,n.y-.008,DZ+.0215),(.008,.199,.0012),mat('band',lin((18,26,42)),.7),rz)
pen=cyl((n.x-.012,n.y+.005,DZ+.027),.0052,.145,mat('brass',lin((196,160,96)),.28,1.0),32,.002); pen.rotation_euler=(math.pi/2,0,math.radians(14))
g=on_z(2300,520,DZ)
lathe([(0,0),(.042,0),(.058,.095),(.053,.099),(.05,.09),(0,.088)],g,mat('pot',lin((188,118,86)),.75))
greens=[mat('leaf%d'%i,lin(c),.45) for i,c in enumerate([(62,100,52),(84,124,62),(48,82,44)])]
random.seed(4)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=1); base=bpy.context.object
for q in base.data.polygons: q.use_smooth=True
meshes=[]
for m in greens:
    me=base.data.copy(); me.materials.append(m); meshes.append(me)
bpy.data.objects.remove(base)
for i in range(130):
    a=random.uniform(0,6.283); el=random.uniform(.15,1.45); ln=random.uniform(.03,.11)
    d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)))
    o=bpy.data.objects.new('lf',random.choice(meshes)); S.collection.objects.link(o)
    o.location=g+Vector((0,0,.095))+d*ln; o.scale=(.027,.015,.0022); o.rotation_euler=d.to_track_quat('X','Z').to_euler()
dk=mat('proxy',(.05,.05,.05),.8)
o=box((0,dep/2+.005,DZ/2),(.358,dep+.004,-DZ-.001),dk); o.visible_camera=False
th=math.radians(108); hinge=np.array([0,dep+.01,0.0]); up=np.array([0,-math.cos(th),math.sin(th)]); nrm=np.cross(up,[1,0,0])
pts=[on_plane(u,v,hinge,nrm) for u,v in [(189,-50),(1839,-20),(1790,950),(283,985)]]
me=bpy.data.meshes.new('q'); me.from_pydata(pts,[],[(0,1,2,3)]); o=bpy.data.objects.new('q',me); S.collection.objects.link(o); o.visible_camera=False; me.materials.append(dk)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; bg.inputs['Color'].default_value=(.9,.91,.95,1); bg.inputs['Strength'].default_value=.55
def area(loc,size,power,col,tgt):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col
    o=bpy.data.objects.new('a',l); S.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
area((-.9,.05,.65),.35,14,(1,.95,.86),(0,.15,0))
area((.8,-.5,.5),.9,3,(.9,.93,1),(0,.15,0))
area((.2,far+.2,.7),.5,3,(1,.93,.84),(0,far+.5,.1))
X0,Y0,SIDE=-390,-820,3000
cam=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cam); S.collection.objects.link(o); S.camera=o
M3=Matrix((R.T@np.diag([1,-1,-1])).tolist()).to_4x4(); M3.translation=Vector(C); o.matrix_world=M3
cam.sensor_width=36; cam.lens=36*f/SIDE; cam.shift_x=(X0+SIDE/2-cx)/SIDE; cam.shift_y=-(Y0+SIDE/2-cy)/SIDE
cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((0,.12,0))-Vector(C)).length; cam.dof.aperture_fstop=1.3
S.render.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=6
S.render.resolution_x=S.render.resolution_y=RES
S.view_settings.view_transform='Standard'
S.render.filepath='/home/claude/studio/bg.png'
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()
v=world_to_camera_view(S,o,Vector((-.18,0,0)))
print('check FL px',X0+v.x*SIDE,Y0+(1-v.y)*SIDE)
bpy.ops.render.render(write_still=True)

(function(){
'use strict';
var root=document.documentElement;
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var fine=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)').matches;
var mobile=Math.min(innerWidth,screen.width||innerWidth)<720;

/* ---------- CSS 3D: scroll reveal + pointer tilt ---------- */
var REVEAL='.ph,.g div,.app,.nw,.mem,.ct>div,details,section>h2';
var TILT='.ph,.g div,.app';
var io=null;
if('IntersectionObserver' in window&&!reduce){
  io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){var el=e.target;io.unobserve(el);el.classList.add('in');setTimeout(function(){el.classList.add('done')},950)}
  })},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
}
function tilt(el){
  if(!fine||reduce||el.__t3)return;el.__t3=1;el.classList.add('t3');
  el.addEventListener('pointermove',function(ev){
    var r=el.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width-.5,y=(ev.clientY-r.top)/r.height-.5;
    var m=el.classList.contains('ph')?9:5;
    el.style.transform='perspective(900px) rotateY('+(x*m).toFixed(2)+'deg) rotateX('+(-y*m).toFixed(2)+'deg) translateZ(8px)';
  });
  el.addEventListener('pointerleave',function(){el.style.transform=''});
}
function scan(){
  document.querySelectorAll(REVEAL).forEach(function(el){
    if(el.__r3||el.closest('dialog')||el.closest('.xtra'))return;el.__r3=1;
    if(io){el.classList.add('r3');io.observe(el)}
  });
  document.querySelectorAll(TILT).forEach(tilt);
}
scan();document.addEventListener('DOMContentLoaded',scan);addEventListener('load',function(){scan();setTimeout(scan,700)});
/* failsafe: never leave content hidden */
setTimeout(function(){document.querySelectorAll('.r3:not(.in)').forEach(function(el){var r=el.getBoundingClientRect();if(r.top<innerHeight){el.classList.add('in','done')}})},2500);

/* ---------- WebGL: 3D thyroid scene ---------- */
if(!window.THREE)return;
var T=window.THREE,cv=document.createElement('canvas'),renderer;
cv.id='bg3d';cv.setAttribute('aria-hidden','true');
try{
  renderer=new T.WebGLRenderer({canvas:cv,antialias:!mobile,alpha:true,powerPreference:'low-power'});
}catch(e){return}
document.body.insertBefore(cv,document.body.firstChild);
renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,mobile?1.25:1.5));
renderer.setClearColor(0x000000,0);
var scene=new T.Scene(),cam=new T.PerspectiveCamera(38,1,.1,100);cam.position.set(0,0,10);
var hemi=new T.HemisphereLight(0xffffff,0x405560,.95),dir=new T.DirectionalLight(0xffffff,.9);
dir.position.set(3,4,6);scene.add(hemi,dir);

var group=new T.Group();scene.add(group);

function organic(g,seed){
  var p=g.attributes.position,v=new T.Vector3();
  for(var i=0;i<p.count;i++){
    v.fromBufferAttribute(p,i);
    var y=v.y;
    var taper=1-.12*y;                      /* narrower upper pole */
    v.x*=taper*.95;v.z*=.6*taper;v.y*=1.45;
    var n=Math.sin(v.x*3.1+seed)*.035+Math.sin(v.y*2.3+seed*2)*.04+Math.sin(v.z*4.2+v.y*1.7)*.025;
    var l=v.length()||1;v.multiplyScalar(1+n/l*2);
    p.setXYZ(i,v.x,v.y,v.z);
  }
  g.computeVertexNormals();return g;
}
var solidMat=new T.MeshStandardMaterial({color:0xb08a3a,roughness:.55,metalness:.1,transparent:true,opacity:.55});
var wireMat=new T.LineBasicMaterial({color:0xb08a3a,transparent:true,opacity:.35});
var ringMat=new T.LineBasicMaterial({color:0xb08a3a,transparent:true,opacity:.3});
var tracMat=new T.LineBasicMaterial({color:0xb08a3a,transparent:true,opacity:.18});
var ptMat=new T.PointsMaterial({color:0xb08a3a,size:.07,sizeAttenuation:true,transparent:true,opacity:.75,depthWrite:false});

function addMesh(geo,pos,rot){
  var m=new T.Mesh(geo,solidMat),w=new T.LineSegments(new T.WireframeGeometry(geo),wireMat);
  [m,w].forEach(function(o){o.position.copy(pos);if(rot)o.rotation.copy(rot);group.add(o)});
}
var seg=mobile?[22,16]:[30,22];
addMesh(organic(new T.SphereGeometry(1,seg[0],seg[1]),1),new T.Vector3(-1.1,0,0),new T.Euler(0,0,.14));
addMesh(organic(new T.SphereGeometry(1,seg[0],seg[1]),4),new T.Vector3(1.1,0,0),new T.Euler(0,0,-.14));
var isth=new T.SphereGeometry(1,20,14);isth.scale(.95,.26,.42);
addMesh(isth,new T.Vector3(0,-.55,.05));
var pyr=new T.ConeGeometry(.16,.8,12,1);
addMesh(pyr,new T.Vector3(0,.55,.05));

/* trachea rings behind the gland */
for(var k=-5;k<=5;k++){
  var rg=new T.TorusGeometry(.78,.1,6,24),rl=new T.LineSegments(new T.WireframeGeometry(rg),tracMat);
  rl.rotation.x=Math.PI/2;rl.position.set(0,k*.55,-.95);rl.scale.set(1,1,.8);group.add(rl);
}
/* feedback-loop rings */
function ring(r,rx,ry,speed){
  var pts=[],i;for(i=0;i<=120;i++){var a=i/120*Math.PI*2;pts.push(new T.Vector3(Math.cos(a)*r,Math.sin(a)*r,0))}
  var l=new T.Line(new T.BufferGeometry().setFromPoints(pts),ringMat);l.rotation.set(rx,ry,0);l.userData.s=speed;group.add(l);return l;
}
var rings=[ring(3.1,1.2,.3,.25),ring(3.6,.5,1.0,-.18)];

/* hormone particles */
var N=mobile?70:150,ppos=new Float32Array(N*3),pvel=new Float32Array(N);
function resetP(i,anywhere){
  var a=Math.random()*Math.PI*2,r=1.8+Math.random()*3.4;
  ppos[i*3]=Math.cos(a)*r;ppos[i*3+1]=anywhere?(Math.random()*8-4):-4;ppos[i*3+2]=Math.sin(a)*r*.6;
  pvel[i]=.15+Math.random()*.35;
}
for(var i=0;i<N;i++)resetP(i,true);
var pg=new T.BufferGeometry();pg.setAttribute('position',new T.BufferAttribute(ppos,3));
var pts=new T.Points(pg,ptMat);group.add(pts);

/* theme (reads the site's own CSS variables) */
function theme(){
  var cs=getComputedStyle(root),gold=cs.getPropertyValue('--gold').trim()||'#9a7a2e';
  var bg=(cs.getPropertyValue('--bg').trim()||'#f7f5f0');
  var dark=(function(h){h=h.replace('#','');if(h.length===3)h=h.replace(/(.)/g,'$1$1');var n=parseInt(h,16);return ((n>>16&255)*.299+(n>>8&255)*.587+(n&255)*.114)<110})(bg);
  [solidMat,wireMat,ringMat,tracMat,ptMat].forEach(function(m){m.color.set(gold)});
  solidMat.opacity=dark?.34:.26;wireMat.opacity=dark?.3:.24;ringMat.opacity=dark?.34:.26;
  hemi.intensity=dark?.75:.95;dir.intensity=dark?1.1:.9;
  base=mobile?(dark?.8:.7):1;cv.style.opacity=mobile?(dark?.5:.4):(dark?.8:.7);
}
var base=1;
theme();
if(window.matchMedia)try{matchMedia('(prefers-color-scheme: dark)').addEventListener('change',theme)}catch(e){}
new MutationObserver(theme).observe(root,{attributes:true,attributeFilter:['data-theme','class','style']});

/* sizing */
var W=0,H=0;
function resize(){
  var w=innerWidth,h=innerHeight;if(w===W&&Math.abs(h-H)<140)return;W=w;H=h;
  renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();
}
resize();addEventListener('resize',resize);

/* interaction */
var mx=0,my=0,sx=0,sy=0,sp=0,sTarget=0;
function onScroll(){var d=Math.max(1,root.scrollHeight-innerHeight);sTarget=Math.min(1,Math.max(0,scrollY/d))}
onScroll();addEventListener('scroll',onScroll,{passive:true});
if(fine)addEventListener('pointermove',function(e){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5},{passive:true});

var t0=performance.now(),last=0;
function frame(now){
  if(!reduce)requestAnimationFrame(frame);
  if(document.hidden)return;
  if(mobile&&now-last<33)return;last=now;
  var t=(now-t0)/1000;
  sp+=(sTarget-sp)*.06;sx+=(mx-sx)*.05;sy+=(my-sy)*.05;
  var aspect=cam.aspect,xr=mobile?0:Math.min(2.6,aspect*1.25);
  var sc=mobile?.7:.82;
  group.scale.setScalar(sc);
  group.position.x=Math.sin(sp*Math.PI*2+.6)*xr;
  group.position.y=.4-sp*1.2+Math.sin(t*.6)*.12;
  group.rotation.y=t*.22+sp*Math.PI*2+sx*.9;
  group.rotation.x=.12+sy*.5+Math.sin(t*.4)*.04;
  rings.forEach(function(r){r.rotation.z+=r.userData.s*.01});
  var p=pg.attributes.position.array;
  for(var i=0;i<N;i++){p[i*3+1]+=pvel[i]*.012;if(p[i*3+1]>4.2)resetP(i,false)}
  pg.attributes.position.needsUpdate=true;
  renderer.render(scene,cam);
}
if(reduce){renderer.render(scene,cam);addEventListener('resize',function(){renderer.render(scene,cam)})}
else requestAnimationFrame(frame);
})();

import sys,re
from playwright.sync_api import sync_playwright
from pathlib import Path
P=Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    br=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=br.new_page(viewport={'width':1100,'height':700})
    pg.on('console',lambda m:print('C',m.text[:400])); pg.on('pageerror',lambda e:print('ERR',e))
    def r(route):
        u=route.request.url
        if 'three@' in u: route.fulfill(path=str(P/'node_modules/three/build'/u.split('/')[-1]),content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
        elif 'localhost' in u: route.fulfill(path=str(P/'index.html'),content_type='text/html')
        else: route.abort()
    pg.route('**/*',r)
    pg.goto('http://localhost/'); pg.wait_for_function('window.tt'); pg.evaluate('tt.renderer.setAnimationLoop(null)')
    print(pg.evaluate('''()=>{ const o={};
      const f=tt.ballState(); f.x=.3;f.y=.76+.02+.3;f.z=.7; let up=0,b=0; for(let i=0;i<3000&&b<2;i++){ if(tt.step(f,.0005)===1)b++; if(b==1)up=Math.max(up,f.y-.78)} o.rebound=up;
      const g=tt.ballState(); Object.assign(g,{y:.76+.02+.1,z:1.2,vz:-6,wx:-300}); let e; for(let i=0;i<2000&&!e;i++){ const pre=g.vz; e=tt.step(g,.0005); if(e) o.kick=[pre,g.vz]}
      return o}'''))
    print('inverse',pg.evaluate('''()=>{let m=0,mw=0;for(let i=0;i<3000;i++){const f=()=>Math.random()*2-1,b=tt.ballState();Object.assign(b,{vx:f(),vy:f()*2,vz:3+Math.random()*8,wx:f()*300,wy:f()*100,wz:f()*50});const v=tt.V(f()*2,f()*3,-4-Math.random()*8),g=tt.swingFor(b,v,tt.V(f()*400,f()*100,0),tt.RUBBER.spin);tt.swingHit(b,g,tt.RUBBER.spin);m=Math.max(m,Math.hypot(b.vx-v.x,b.vy-v.y,b.vz-v.z));mw=Math.max(mw,Math.hypot(b.wx-g.w.x,b.wy-g.w.y,b.wz-g.w.z))}return [m,mw]}'''))
    print('tunnel',pg.evaluate('''()=>{ const {V,Q,pl,b,step}=tt; let through=0,contacts=0,n=0,maxClose=0,slow=0; const f=()=>Math.random()*2-1; tt.opt.help=0; tt.S.st='over';
      for(let i=0;i<20000;i++){ const dt=[1/72,1/90,1/120,.04][i%4], sp=Math.random()*40, rs=Math.random()*30;
        const q=new Q().setFromAxisAngle(V(f(),f(),f()).normalize(),f()*3), nn=V(0,0,1).applyQuaternion(q), w=V(f(),f(),f()).multiplyScalar(15);
        // racket arrives at centre c at time tm; ball aimed at a point on the blade then
        const c=V(0,3,0), tm=dt*(1.2+Math.random()*2), rv=nn.clone().multiplyScalar(rs).add(V(f(),f(),f()).multiplyScalar(4)), hitP=V(f()*.045,f()*.045,0).applyQuaternion(q);
        const bv=nn.clone().multiplyScalar(-sp).add(V(f(),f(),f()).multiplyScalar(3));
        const pose=t=>{const k=t-tm,p=c.clone().addScaledVector(rv,k),l=w.length(),qq=new Q().setFromAxisAngle(w.clone().normalize(),l*k).multiply(q);return[p,qq]};
        const bp=c.clone().add(hitP).addScaledVector(bv,-tm); Object.assign(b,{x:bp.x,y:bp.y,z:bp.z,vx:bv.x,vy:bv.y,vz:bv.z,wx:f()*900,wy:f()*900,wz:f()*900}); pl.on=false; pl.has=false;
        tt.trackRacket(...pose(0),dt); const v0=pl.v; pl.v.copy(rv); pl.w.copy(w); let t=0,hit=false; const rel=()=>V(b.x,b.y,b.z).sub(pl.p).applyQuaternion(pl.q.clone().invert()); const side=Math.sign(rel().z); if(rel().z<.03) continue; n++; maxClose=Math.max(maxClose,sp+rs);
        const vb={x:b.vx,y:b.vy,z:b.vz}; let passed=false;
        for(let k=0;k<6;k++){ t+=dt; tt.trackRacket(...pose(t),dt); const N=Math.ceil(Math.max(dt/.0005,dt*(sp+rs+5)/.004)); for(let j=1;j<=N;j++){ const h=dt/N; b.x+=b.vx*h;b.y+=b.vy*h;b.z+=b.vz*h; const a=b.vz+b.vx; const o=pl.has?pl.rel.clone():null; tt.vrContact(j/N); if(a!==b.vz+b.vx) hit=true;
  if(o){const z=pl.rel; if(o.z*z.z<0){const u=o.z/(o.z-z.z),x=o.x+(z.x-o.x)*u,y=o.y+(z.y-o.y)*u; if((x/.076)**2+(y/.08)**2<1){passed=true; if(slow++<4)console.log('THRU',JSON.stringify([o,z,hit,dt,N,sp,rs]))}}} } 
          }
        if(hit)contacts++; if(passed)through++; }
      tt.S.st='ready'; tt.S.wait=.1; pl.on=false; return {n,contacts,through,maxClose}}'''))
    print(pg.evaluate('''()=>{ const out={},S=tt.S; let R=0,pts=0,hits=0,lens=[],why={},prev='',maxms=0,pl=-1; 
      for(let i=0;i<72*300;i++){ const t=performance.now(); tt.tickGame(1/72); maxms=Math.max(maxms,performance.now()-t); if(S.last!==pl){hits++;pl=S.last}
        if(S.st!==prev){ if(S.st==='over'||S.st==='won'){pts++;lens.push(hits); const m=document.getElementById('hinttext').textContent.split('.')[0]; why[m]=(why[m]||0)+1} if(S.st==='ready'){hits=0;pl=-1} prev=S.st}}
      return {pts,avg:lens.reduce((a,b)=>a+b,0)/lens.length,max:Math.max(...lens),why,games:S.games,maxms}}'''))
    # perfect-ish mouse bot
    for lv in (0,1,2):
      print(lv,pg.evaluate('''(lv)=>{ tt.opt.level=lv; tt.opt.mode='match'; document.getElementById('flat').click(); tt.draw(.014); tt.camera.updateMatrixWorld(true); const S=tt.S; let why={},prev='';
       const V=tt.camera.position.clone(); let n=0;
       for(let i=0;i<72*240;i++){ const mp=tt.mousePlan; let t=mp&&S.last===1?mp.p:{x:.2,y:1,z:tt.mp.z}; V.set(t.x,t.y,tt.mp.z).project(tt.camera); tt.ptr.x+=(V.x-tt.ptr.x)*.15; tt.ptr.y+=(V.y-tt.ptr.y)*.15;
        if(S.st==='ready'&&S.server===0&&S.wait<-.3){ document.getElementById('c').dispatchEvent(new PointerEvent('pointerdown',{clientX:(tt.ptr.x+1)/2*innerWidth,clientY:(1-tt.ptr.y)/2*innerHeight}));dispatchEvent(new Event('pointerup')) }
        tt.tickGame(1/72); if(S.st!==prev){prev=S.st;if(S.st==='over'||S.st==='won'){const m=document.getElementById('hinttext').textContent;why[m]=(why[m]||0)+1}} }
       return {score:S.score,games:S.games,why}}''',lv))
    br.close()

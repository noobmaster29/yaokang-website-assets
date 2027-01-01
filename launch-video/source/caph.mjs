import {spawn} from 'node:child_process';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';
const base='https://yaokanghealth.com',S=ms=>new Promise(r=>setTimeout(r,ms)),port=9985;
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'ykt-'));
const c=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port='+port,'--user-data-dir='+dir,'--no-first-run','--hide-scrollbars','--host-resolver-rules=MAP *.googletagmanager.com 127.0.0.1, MAP *.google-analytics.com 127.0.0.1, MAP *.facebook.net 127.0.0.1, MAP *.facebook.com 127.0.0.1','about:blank'],{stdio:'ignore'});
let t;for(let i=0;i<50;i++){try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type=='page');if(t)break}catch{}await S(200)}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const P={},errs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)P[m.id]?.(m.result??m.error);else if(m.method=='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.exception?.description?.slice(0,150))};
const s=(method,params={})=>new Promise(r=>{P[++id]=r;ws.send(JSON.stringify({id,method,params}))});
const E=async x=>{const r=await s('Runtime.evaluate',{expression:`(async()=>{${x}})()`,awaitPromise:true,returnByValue:true});return r.exceptionDetails?'ERR '+r.exceptionDetails.exception?.description:r.result?.value};
const go=async p=>{await s('Page.navigate',{url:base+p});await S(5000)};
const shot=async n=>fs.writeFileSync('v/a/w_'+n+'.png',Buffer.from((await s('Page.captureScreenshot',{format:'png'})).data,'base64'));
const vp=(w,h)=>s('Emulation.setDeviceMetricsOverride',{width:w,height:h,deviceScaleFactor:3,mobile:false});
await s('Page.enable');await s('Runtime.enable');await vp(390,800);

const full=async(n,H)=>{const r=await s('Page.captureScreenshot',{format:'jpeg',quality:93,captureBeyondViewport:true,clip:{x:0,y:0,width:390,height:H,scale:1}});fs.writeFileSync('v/a/w_'+n+'.jpg',Buffer.from(r.data,'base64'))};
const lazy=async()=>{await E(`for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0);await new Promise(r=>setTimeout(r,900))`)};
await go('/zh');console.log(await E('return Shopify.theme.name+" "+[...document.fonts].filter(f=>f.status=="loaded").map(f=>f.family).filter((x,i,a)=>a.indexOf(x)==i)'));await lazy();await shot('home0');await full('home',3600);
console.log(errs);ws.close();c.kill();process.exit()
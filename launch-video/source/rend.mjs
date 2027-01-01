// node rend.mjs still t1,t2,.. | node rend.mjs seg <from> <to> <fps> <sub> <outfile> <port>
import {spawn} from 'node:child_process';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import http from 'node:http';
const [mode,...a]=process.argv.slice(2),S=ms=>new Promise(r=>setTimeout(r,ms)),port=+(a[5]||9990),root=path.resolve('v'),WD=!!process.env.WIDE;
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.html')?'text/html':f.endsWith('.png')?'image/png':'image/jpeg'});fs.createReadStream(f).pipe(r)}).listen(port+100,'127.0.0.1');
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'ykv-'));
const c=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--remote-debugging-port='+port,'--user-data-dir='+dir,'--no-first-run','--hide-scrollbars','--force-color-profile=srgb','about:blank'],{stdio:'ignore'});
let t;for(let i=0;i<60;i++){try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type=='page');if(t)break}catch{}await S(200)}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let id=0;const P={};ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){P[m.id](m.result??m.error);delete P[m.id]}else if(m.method=='Runtime.exceptionThrown')console.log('EXC',m.params.exceptionDetails.exception?.description?.slice(0,300));else if(m.method=='Runtime.consoleAPICalled')console.log('LOG',m.params.args.map(x=>x.value).join(' '))};
const s=(method,params={})=>new Promise(r=>{P[++id]=r;ws.send(JSON.stringify({id,method,params}))});
await s('Page.enable');await s('Runtime.enable');await s('Emulation.setDeviceMetricsOverride',{width:WD?1920:1080,height:WD?1080:1920,deviceScaleFactor:1,mobile:false});
await s('Page.navigate',{url:`http://127.0.0.1:${port+100}/film.html${WD?'?wide':''}`});await S(2500);
const rr=await s('Runtime.evaluate',{expression:'window.ready',awaitPromise:true,returnByValue:true});if(mode=='still')console.log('fonts',rr.result?.value||JSON.stringify(rr).slice(0,300));
const shot=async(x,q=96)=>{await s('Runtime.evaluate',{expression:`render(${x})`});return Buffer.from((await s('Page.captureScreenshot',{format:'jpeg',quality:q,optimizeForSpeed:true})).data,'base64')};
if(mode=='still'){const t0=Date.now();for(const x of a[0].split(','))fs.writeFileSync(`v/f_${WD?'w':''}${x}.jpg`,await shot(+x));console.log('ms/frame',(Date.now()-t0)/a[0].split(',').length)}
else{const [f,to,fps,sub,out]=[+a[0],+a[1],+a[2],+a[3],a[4]];
 const vf=sub>1?['-vf',`tmix=frames=${sub}:weights='${Array(sub).fill(1).join(' ')}',select='eq(mod(n\\,${sub})\\,${sub-1})',setpts=N/${fps}/TB`]:[];
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',String(fps*sub),'-i','-',...vf,'-r',String(fps),'-c:v','libx264','-preset','medium','-crf','12','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
 for(let i=f;i<to;i++)for(let k=0;k<sub;k++){const b=await shot((i+(k/sub)*.5)/fps);if(!ff.stdin.write(b))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',out)}
ws.close();c.kill();srv.close();process.exit()

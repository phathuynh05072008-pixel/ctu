import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url));
const mime={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.pdf':'application/pdf','.jpg':'image/jpeg','.xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet','.zip':'application/zip','.md':'text/plain; charset=utf-8'};
http.createServer((req,res)=>{try{const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname);let target=path.resolve(root,'.'+name);if(target!==root&&!target.startsWith(root+path.sep))throw Error();if(fs.statSync(target).isDirectory())target=path.join(target,'index.html');if(!fs.statSync(target).isFile())throw Error();res.writeHead(200,{'Content-Type':mime[path.extname(target)]||'application/octet-stream','Cache-Control':'no-cache','X-Content-Type-Options':'nosniff'});fs.createReadStream(target).pipe(res)}catch{res.writeHead(404);res.end('Khong tim thay tep.')}}).listen(4174,'127.0.0.1',()=>console.log('NLSUD: http://localhost:4174'));

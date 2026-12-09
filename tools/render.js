// Thay mọi <span class="math inline|display">TeX</span> bằng HTML KaTeX dựng sẵn (không cần JS khi xem)
const fs=require('fs'); const katex=require('katex');
const un=s=>s.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,'&');
for(const f of process.argv.slice(2)){
  let h=fs.readFileSync(f,'utf8'); let bad=0;
  h=h.replace(/<span\s+class="math (inline|display)">([\s\S]*?)<\/span>/g,(m,k,t)=>{
    try{return katex.renderToString(un(t),{displayMode:k==='display',throwOnError:true,strict:false,output:'html'});}
    catch(e){bad++;console.error(f,'LỖI:',e.message.slice(0,120));return m;}
  });
  fs.writeFileSync(f,h); console.log(f,'xong, lỗi:',bad);
}

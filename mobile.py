# Chạy trong thư mục repo: python mobile.py   (sửa thẳng index.html, giữ nguyên URL và key của bạn)
import io, sys
CSS = """<style id="mobile-fix">
@media(max-width:600px){
  .top{position:static}.sub{display:none}h1{font-size:1.05rem}
  .wrap{padding:0 8px}.card{padding:10px;margin:8px 0}
  .stat{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
  .stat div{padding:4px 6px;font-size:.72rem;line-height:1.3}.stat b{font-size:1rem}
  button.btn,button.chip,#nav button,input[type=text],input[type=number]{min-height:44px}
  input[type=text],input[type=number],textarea,select{font-size:16px!important}
  .staff{padding:4px;margin:6px 0}.staff.cardn>svg{max-height:150px}
  .kbd{display:none}
  .top .row.small{flex-wrap:nowrap;padding-bottom:6px!important}
  .top .row.small>span{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .top .row.small>button{flex:none;min-height:44px}
  /* đang trả lời: ẩn phần phụ để câu hỏi và ô nhập nằm trong một màn hình */
  .card:has(#dBar,#sBar,#hBar,#nBar)>p,
  .card:has(#dBar,#sBar,#hBar,#nBar) .seg,
  .card:has(#dBar,#sBar,#hBar,#nBar) :is(#dHead,#sHead,#hHead,#nHead) :is(.stat,p,.row){display:none}
}
@media(min-width:601px) and (max-height:900px){
  /* màn hình thấp (laptop, 1600x900): khi đang hỏi và khi chấm, thu gọn để nút "Câu tiếp" không bị khuất */
  .top{position:static}.sub{display:none}
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]){padding:10px 14px;margin:8px 0}
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again])>p,
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]) .seg,
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]) :is(#dHead,#sHead,#hHead,#nHead) :is(.stat,p,.row){display:none}
  .card:has([data-act$=again]) .big{font-size:1.5rem}
  .card:has([data-act$=again]) .tb :is(th,td){padding:3px 8px}
  .card:has([data-act$=again]) p{margin:.2rem 0}
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]) .staff{margin:6px auto}
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]) .staff.cardn>svg{max-height:120px}
  .card:has(#dBar,#sBar,#hBar,#nBar,[data-act$=again]) .staff:not(.cardn)>svg{max-height:180px}
  .card:has([data-act=nagain]) .scroll>svg{max-width:640px;margin:0 auto!important}
}
</style>
"""
KP = """<style id="kp-css">
.kp{display:grid;grid-template-columns:repeat(5,1fr);gap:5px;margin:6px 0}
.kp.num{grid-template-columns:repeat(9,1fr)}
.kp.str{grid-template-columns:repeat(7,1fr)}
.kp button.lb{border:0;background:none;color:var(--mut);font-size:.82rem}
.kp button.sel{background:var(--acc);border-color:var(--acc);color:#fff}
@media(max-width:600px){
  .card:has(.kp) .staff.cardn>svg{max-height:110px}
  .card:has(.kp) p.small{display:none}
  .card:has(.kp) h2{display:none}
  .card:has(.kp) .row{flex-wrap:nowrap}
  .card:has(.kp) .row input{flex:1;min-width:0;width:auto!important}
  .card:has(.kp) p{margin:.2rem 0}
}
.kp button{min-height:44px;padding:0;color:var(--ink);border:1px solid var(--line);border-radius:10px;background:var(--card);font-size:1.05rem;touch-action:manipulation}
.kp button:active{background:var(--accbg)}
input.kp-on{outline:2px solid var(--acc)}
</style>
<script id="kp-js">
/* Trên màn hình cảm ứng: bấm nút thay cho bàn phím của máy */
(function(){
  if(!window.matchMedia('(pointer:coarse)').matches)return;
  const view=document.getElementById('view');
  const isNote=i=>/nốt/i.test(i.placeholder);
  function build(){
    const all=[...view.querySelectorAll('input[id^=dIn],input[id^=sIn],input[id^=hIn],input#tIn')];
    if(!all.length||all[0].dataset.kp)return;
    all.forEach(i=>{i.dataset.kp=1;i.readOnly=true;i.inputMode='none'});
    const note=all.find(isNote),nums=all.filter(i=>i!==note);
    let num=nums[0],last=note||num;
    const mark=()=>nums.length>1&&nums.forEach(i=>i.classList.toggle('kp-on',i===num));
    nums.forEach(i=>i.addEventListener('focus',()=>{num=i;mark()}));
    mark();
    const row=all[0].closest('.row');let anchor=row;
    function pad(keys,cls,press){
      const d=document.createElement('div');d.className='kp '+cls;
      keys.forEach(k=>{const b=document.createElement('button');b.type='button';b.textContent=k;b.onclick=()=>press(k);d.appendChild(b)});
      anchor.after(d);anchor=d;
    }
    const words=i=>i.value.split(' ').filter(Boolean);
    const del=()=>{const w=words(last);w.pop();last.value=w.join(' ')};
    if(note)pad(['Đô','Rê','Mi','Fa','Sol','La','Si','⌫','♯','♭'],'',k=>{
      if(k==='⌫')return del();
      const w=words(note);
      if(k==='♯'||k==='♭'){if(w.length)w[w.length-1]=w[w.length-1].replace(/[♯♭]/,'')+k}
      else if(note.placeholder==='Tên nốt')w.splice(0,w.length,k);
      else w.push(k);
      note.value=w.join(' ');last=note;
    });
    if(num){
      const p=num.placeholder;
      const range=(a,b)=>Array.from({length:b-a+1},(_,i)=>String(a+i));
      const keys=p==='Dây'?range(1,6):p==='Ngăn'?['5','7']:/Ví dụ/.test(p)?range(1,4):range(0,15);
      if(nums.length>1){ /* Ngăn 5 và 7: một hàng cho dây, một hàng cho ngăn */
        nums.forEach(i=>pad((i.placeholder==='Dây'?range(1,6):['5','7']).map(k=>i.placeholder+' '+k),'',k=>{i.value=k.split(' ')[1];last=i}));
        nums.forEach(i=>i.classList.remove('kp-on'));
      }else if(p==='Dây, phím'){ /* hai hàng riêng, không cần dấu cách */
        const v={s:'',f:''};
        const show=()=>{num.value=[v.s&&'dây '+v.s,v.f&&'phím '+v.f].filter(Boolean).join(' ')};
        const set=(t,k,b)=>{v[t]=k;show();[...b.parentNode.children].forEach(x=>x.classList.toggle('sel',x===b))};
        [['s','Dây',range(1,6),'str'],['f','Phím',range(0,15),'num']].forEach(([t,label,ks,cls])=>{
          pad([label].concat(ks),cls,()=>{});
          [...anchor.children].forEach((b,i)=>{if(!i){b.disabled=true;b.className='lb'}else b.onclick=()=>set(t,b.textContent,b)});
        });
      }else pad(keys.concat('⌫'),'num',k=>{
        if(k==='⌫'){last=num;return del()}
        const w=words(num);
        if(p==='Dây, phím'){if(w.length>=2)w.length=0;w.push(k)}
        else if(/Ví dụ/.test(p))w.push(k);
        else w.splice(0,w.length,k);
        num.value=w.join(' ');last=num;
      });
    }
    const card=row.closest('.card');if(card)card.scrollIntoView();
  }
  new MutationObserver(build).observe(view,{childList:true,subtree:true});
  build();
})();
</script>
"""
ACCT = r"""<style id="acct-css">
.top .wrap{position:relative}
.top h1{padding-right:112px;min-height:44px}
#acct{position:absolute;right:14px;top:8px}
#acct .av{width:36px;height:36px;border-radius:50%;border:0;background:var(--acc);color:#fff;font-weight:700;cursor:pointer;position:relative}
#acct .av.warn::after{content:'';position:absolute;right:-1px;top:-1px;width:10px;height:10px;border-radius:50%;background:var(--bad);border:2px solid var(--card)}
#acct .menu{position:absolute;right:0;top:44px;width:250px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px;box-shadow:0 8px 24px #0005;z-index:9;font-size:.86rem;overflow-wrap:anywhere}
#acct .menu .btn{width:100%;margin-top:8px}
#acct .in{min-height:36px!important;padding:4px 10px}
#acct [hidden]{display:none!important}
</style>
<script id="acct-js">
(function(){
  const box=[...document.querySelectorAll('.top .wrap>.row.small')].pop();
  if(!box)return;
  const msg=box.querySelector('span'),btn=box.querySelector('button');
  const root=document.createElement('div');root.id='acct';
  root.innerHTML='<button type="button" class="btn sm in">Đăng nhập</button><button type="button" class="av" aria-label="Tài khoản"></button><div class="menu" hidden></div>';
  const [login,av,menu]=root.children;
  box.parentNode.appendChild(root);menu.append(msg,btn);box.remove();
  let email='';
  function draw(){
    const on=btn.textContent==='Đăng xuất',m=msg.textContent.match(/\S+@\S+/);
    if(m)email=m[0];
    login.hidden=on;av.hidden=!on;if(!on){menu.hidden=true;email=''}
    av.textContent=(email[0]||'?').toUpperCase();av.title=email;
    av.classList.toggle('warn',/^Chưa đồng bộ/.test(msg.textContent));
  }
  login.onclick=()=>btn.click();
  av.onclick=()=>{menu.hidden=!menu.hidden};
  document.addEventListener('click',e=>{if(!root.contains(e.target))menu.hidden=true});
  new MutationObserver(draw).observe(menu,{subtree:true,childList:true,characterData:true});
  draw();
})();
</script>
"""
s = io.open('index.html', encoding='utf-8', newline='').read()
import re
# gỡ bản sửa cũ (nếu đã chạy trước đó) để chạy lại được nhiều lần
for pat in (r'<style id="mobile-fix">.*?</style>\r?\n?', r'<style id="kp-css">.*?</style>\r?\n?', r'<script id="kp-js">.*?</script>\r?\n?', r'<style id="acct-css">.*?</style>\r?\n?', r'<script id="acct-js">.*?</script>\r?\n?'):
    s = re.sub(pat, '', s, flags=re.S)
def before(tag, block):
    global s
    i = s.rindex(tag)
    s = s[:i] + block + s[i:]
before('</head>', CSS)
before('</body>', KP)
before('</body>', ACCT)
edits = [
    ('const NUT=80,SC=1280,GAP=30,', 'const NUT=80,SC=1280,GAP=window.innerWidth<600?46:30,'),
    ('min-width:${Math.round(W*.84)}px', 'min-width:${Math.round(W*(window.innerWidth<600?.64:.84))}px'),
]
for old, new in edits:
    if new in s:
        continue
    if old not in s:
        sys.exit('Không tìm thấy đoạn cần sửa: ' + old)
    s = s.replace(old, new, 1)
io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
print('Xong.')

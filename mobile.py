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
  /* đang trả lời: ẩn phần phụ để câu hỏi và ô nhập nằm trong một màn hình */
  .card:has(#dBar,#sBar,#hBar,#nBar)>p,
  .card:has(#dBar,#sBar,#hBar,#nBar) .seg,
  .card:has(#dBar,#sBar,#hBar,#nBar) :is(#dHead,#sHead,#hHead,#nHead) :is(.stat,p,.row){display:none}
}
</style>
"""
s = io.open('index.html', encoding='utf-8', newline='').read()
if 'id="mobile-fix"' in s:
    sys.exit('index.html đã được sửa rồi.')
edits = [
    ('</head>', CSS + '</head>'),
    # cần đàn: dây cách xa hơn để dễ bấm, thu vừa để thấy được ngăn 0-7
    ('const NUT=80,SC=1280,GAP=30,', 'const NUT=80,SC=1280,GAP=window.innerWidth<600?46:30,'),
    ('min-width:${Math.round(W*.84)}px', 'min-width:${Math.round(W*(window.innerWidth<600?.64:.84))}px'),
]
for old, new in edits:
    if old not in s:
        sys.exit('Không tìm thấy đoạn cần sửa: ' + old)
    s = s.replace(old, new, 1)
io.open('index.html', 'w', encoding='utf-8', newline='').write(s)
print('Xong.')

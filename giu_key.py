# Chạy trong thư mục repo sau khi chép index.html mới vào: python giu_key.py
# Lấy SUPABASE_URL và SUPABASE_KEY từ bản index.html đã commit gần nhất, điền vào bản mới.
import io, re, subprocess, sys
old = subprocess.check_output(['git', 'show', 'HEAD:index.html']).decode('utf-8')
new = io.open('index.html', encoding='utf-8', newline='').read()
for name in ('SUPABASE_URL', 'SUPABASE_KEY'):
    pat = r"const %s=(['\"])(.*?)\1;" % name
    m = re.search(pat, old)
    if not m or not m.group(2):
        sys.exit('Bản đã commit không có %s. Hãy điền tay vào index.html.' % name)
    new, n = re.subn(pat, lambda _: "const %s='%s';" % (name, m.group(2)), new, count=1)
    if n != 1:
        sys.exit('Không tìm thấy dòng %s trong index.html mới.' % name)
io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
print('Đã điền URL và key.')

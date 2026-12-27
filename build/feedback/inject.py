# Puts the "Was this guide useful?" box into finished pages (safe to run again: replaces the old copy).
# Usage: python3 inject.py page.html [page.html ...]
# Guides need sections with id p-home and p-more; the dzcharlie.com home page needs <div id="feedback">.
import os, re, sys
box = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'feedback.html'), encoding='utf8', newline='').read()
for f in sys.argv[1:]:
    s = open(f, encoding='utf8', newline='').read()
    s = re.sub(r'<!-- feedback start.*?<!-- feedback end -->\n?', '', s, flags=re.S)
    i = s.rfind('</body>')
    assert i > 0, f
    open(f, 'w', encoding='utf8', newline='').write(s[:i] + box + s[i:])
    print('ok', f)

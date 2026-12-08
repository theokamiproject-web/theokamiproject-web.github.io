# 日本語の改行位置を文節でそろえる（BudouXで文節を区切り、<wbr>を入れる）
import os, re, sys, html
from html.parser import HTMLParser
import budoux

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = budoux.load_default_japanese_parser()
JP = re.compile(r'[぀-ヿ一-鿿]')
SKIP_TAGS = {'script', 'style', 'title', 'noscript'}
PUNCT = set('、。」』）！？・…ー〜～')


def chunks(text):
    parts = P.parse(text)
    out = []
    for c in parts:
        core = ''.join(ch for ch in c if ch not in PUNCT and not ch.isspace())
        # 1文字だけの文節（例：「会」）は前につなげて、1文字だけ次の行に落ちるのを防ぐ
        if out and len(core) <= 2:
            out[-1] += c
        else:
            out.append(c)
    return out


class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        self.out.append(self.get_starttag_text())
        if tag not in ('br', 'img', 'meta', 'link', 'input', 'wbr', 'source'):
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        self.out.append(f'</{tag}>')
        while self.stack:
            if self.stack.pop() == tag:
                break

    def handle_data(self, d):
        if (any(t in SKIP_TAGS for t in self.stack) or 'body' not in self.stack
                or not JP.search(d) or 'http' in d or '@' in d):
            self.out.append(d)
            return
        lead = d[:len(d) - len(d.lstrip())]
        trail = d[len(d.rstrip()):]
        core = d.strip()
        # 文字参照（&amp; など）は区切らない
        segs = re.split(r'(&[#a-zA-Z0-9]+;)', core)
        res = []
        for s in segs:
            if not s:
                continue
            if s.startswith('&') and s.endswith(';'):
                res.append(s)
            else:
                res.append('<wbr>'.join(chunks(s)))
        self.out.append(lead + ''.join(res) + trail)

    def handle_entityref(self, name):
        self.out.append(f'&{name};')

    def handle_charref(self, name):
        self.out.append(f'&#{name};')

    def handle_comment(self, d):
        self.out.append(f'<!--{d}-->')

    def handle_decl(self, d):
        self.out.append(f'<!{d}>')


def run(path):
    src = open(path, encoding='utf-8').read()
    t = T()
    t.feed(src)
    t.close()
    open(path, 'w', encoding='utf-8').write(''.join(t.out))


files = [os.path.join(R, 'index.html'), os.path.join(R, '404.html')] + [
    os.path.join(R, d, 'index.html') for d in ('about', 'service', 'works', 'contents', 'contact')]
for f in files:
    run(f)
print('wbr inserted:', len(files), 'files')

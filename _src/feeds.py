# note と YouTube の新着を取り込み、「聴く・読む・観る」ページの「最新の投稿」欄をつくる。
# 取得に失敗したときは feeds_cache.json（前回分）を使い、ページは壊さない。
import os, json, re, io, html, urllib.request
import xml.etree.ElementTree as ET

B = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(B)
CACHE = os.path.join(B, 'feeds_cache.json')
EXCLUDE = os.path.join(B, 'exclude.txt')   # 載せたくない記事・動画のURLかIDを1行ずつ
IMG = os.path.join(R, 'img', 'feed')
NOTE_RSS = 'https://note.com/masaka38/rss'
YT_RSS = 'https://www.youtube.com/feeds/videos.xml?channel_id=UCZmbCGHd5HIDwcXijCOsXig'
N = 3
UA = {'User-Agent': 'Mozilla/5.0 (site-builder)'}


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return r.read()


def _d(rfc):
    from email.utils import parsedate_to_datetime
    return parsedate_to_datetime(rfc).strftime('%Y.%m.%d')


def _excluded():
    if not os.path.exists(EXCLUDE):
        return []
    return [l.strip() for l in open(EXCLUDE, encoding='utf-8') if l.strip() and not l.startswith('#')]


def _fetch():
    ex = _excluded()
    skip = lambda u: any(e in u for e in ex)
    out = {'note': [], 'yt': []}
    r = ET.fromstring(_get(NOTE_RSS))
    for it in r.findall('.//item'):
        u = it.findtext('link')
        if skip(u):
            continue
        out['note'].append({'url': u, 'title': it.findtext('title'), 'date': _d(it.findtext('pubDate')),
                            'thumb': it.findtext('{http://search.yahoo.com/mrss/}thumbnail') or ''})
        if len(out['note']) == N:
            break
    ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
    r = ET.fromstring(_get(YT_RSS))
    seen = set()
    for e in r.findall('a:entry', ns):
        v = e.findtext('yt:videoId', namespaces=ns); t = e.findtext('a:title', namespaces=ns)
        if t in seen or skip(v):
            continue
        seen.add(t)
        out['yt'].append({'url': 'https://www.youtube.com/watch?v=' + v, 'title': t,
                          'date': e.findtext('a:published', namespaces=ns)[:10].replace('-', '.'),
                          'thumb': f'https://i.ytimg.com/vi/{v}/hqdefault.jpg', 'id': v})
        if len(out['yt']) == N:
            break
    return out


def _save_thumbs(data):
    from PIL import Image
    os.makedirs(IMG, exist_ok=True)
    keep = set()
    for kind in ('note', 'yt'):
        for i, d in enumerate(data[kind]):
            name = f'{kind}-{i}.webp'
            try:
                im = Image.open(io.BytesIO(_get(d['thumb']))).convert('RGB')
                w, h = im.size; th = round(w * 9 / 16)
                if h > th:
                    im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
                im.resize((640, 360), Image.LANCZOS).save(os.path.join(IMG, name), quality=70)
                d['img'] = 'feed/' + name
            except Exception:
                d['img'] = ''
            keep.add(name)
    for f in os.listdir(IMG):
        if f not in keep:
            os.remove(os.path.join(IMG, f))


def latest_html():
    if os.environ.get('SKIP_FEEDS'):
        data = None
    else:
        try:
            data = _fetch()
            _save_thumbs(data)
            json.dump(data, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        except Exception as e:
            print('feeds: 取得失敗、前回分を使います', e)
            data = None
    if data is None:
        if not os.path.exists(CACHE):
            return ''
        data = json.load(open(CACHE, encoding='utf-8'))

    def card(d, tag):
        img = f'<img src="../img/{d["img"]}" width="640" height="360" alt="" loading="lazy">' if d.get('img') else ''
        return (f'<a class="card" href="{html.escape(d["url"])}" rel="noopener">{img}<div class="b">'
                f'<span class="tag">{tag}</span><h3>{html.escape(d["title"])}</h3><p>{d["date"]}</p></div></a>')
    body = ''
    if data['note']:
        body += '<h3 class="latest-h">note</h3><div class="cards">' + ''.join(card(d, '読む') for d in data['note']) + '</div>'
    if data['yt']:
        body += '<h3 class="latest-h">YouTube</h3><div class="cards">' + ''.join(card(d, '観る') for d in data['yt']) + '</div>'
    if not body:
        return ''
    return ('<section class="latest-s"><div class="wrap">'
            '<h2><span class="en">NEW</span>最新の投稿</h2>'
            '<p class="sub-lead">noteとYouTubeの新着です（毎月1日に自動で更新）。ポッドキャストは上のプレーヤーで最新回が聴けます。</p>'
            + body + '</div></section>\n')

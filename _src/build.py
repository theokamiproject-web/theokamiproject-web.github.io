import os, json, shutil, urllib.parse
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B=os.path.dirname(os.path.abspath(__file__))
BASE='https://theokamiproject-web.github.io/'
import re
CSS=re.sub(r'\s*\n\s*','',re.sub(r'/\*.*?\*/','',open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'style.css')).read(),flags=re.S))
# 連絡先アドレスは本人が環境変数 SITE_MAIL で渡す。未設定なら置き換え用の印を入れる
MAIL=os.environ.get('SITE_MAIL','')
if not MAIL:
    # 公開中のページに載っているアドレスを引き継ぐ
    _m=re.search(r'href="mailto:([^"]+)"',open(os.path.join(R,'index.html'),encoding='utf-8').read()) if os.path.exists(os.path.join(R,'index.html')) else None
    MAIL=_m.group(1) if _m else '__SITE_MAIL__'
YACT='https://theokamiproject-web.github.io/yact-site/'
NAV=[('','TOP'),('about/','ABOUT'),('service/','SERVICE'),('works/','WORKS'),('contents/','CONTENTS'),('contact/','CONTACT')]

def page(path,title,desc,body,og_img='img/og-2026b.jpg',extra_head=''):
    depth=path.count('/')
    pre='../'*depth
    nav=''.join(
        f'<li><a href="{pre}{p}"{' class="cta"' if p=="contact/" else ""}{' aria-current="page"' if p==path else ""}>{n}</a></li>' for p,n in NAV)
    html=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="OKAMI企画">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}{og_img}">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B1A18">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%231B1A18'/%3E%3Ccircle cx='32' cy='32' r='17' fill='none' stroke='%23F6F3EE' stroke-width='5'/%3E%3Ccircle cx='32' cy='32' r='5' fill='%23A8322A'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@600;700&display=swap" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@600;700&display=swap"></noscript>
<link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<style>{CSS}</style>
{extra_head}</head>
<body>
<header class="site-h"><div class="wrap">
<a class="logo" href="{pre or './'}">OKAMI企画<small>THE OKAMI PROJECT</small></a>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">MENU</button>
<ul class="nav" id="nav">{nav}</ul>
</div></header>
<main>
{body}
</main>
<footer class="site-f"><div class="wrap">
<div>
<b>OKAMI企画</b>
<p style="margin:10px 0 0">代表：真坂 雅<br>所在地：秋田県由利本荘市<br>設立：2013年12月1日<br>お問い合わせ：<a href="mailto:{MAIL}">{MAIL}</a></p>
</div>
<div><ul>
<li><a href="https://twitter.com/theOKAMIproject" rel="noopener">X（@theOKAMIproject）</a></li>
<li><a href="https://www.youtube.com/@theokamiproject8484" rel="noopener">YouTube</a></li>
<li><a href="https://note.com/masaka38" rel="noopener">note（真坂雅）</a></li>
<li><a href="https://www.instagram.com/m_lucky_strike/" rel="noopener">Instagram（真坂雅）</a></li>
<li><a href="https://open.spotify.com/show/6Y01lRiqQy7P388id684Ou" rel="noopener">ポッドキャスト（Spotify）</a></li>
<li><a href="{YACT}">由利本荘市民劇団を立ち上げる会</a></li>
<li><a href="https://noatoybox.jimdosite.com/" rel="noopener">ノアノオモチャバコ</a></li>
</ul></div>
<p class="copy">© 2013–2026 OKAMI企画</p>
</div></footer>
</body>
</html>
'''
    out=os.path.join(R,path,'index.html')
    os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w').write(html)

ORG=json.dumps({"@context":"https://schema.org","@type":"Organization","name":"OKAMI企画","alternateName":"THE OKAMI PROJECT","url":BASE,"email":MAIL,"foundingDate":"2013-12-01",
 "founder":{"@type":"Person","name":"真坂 雅","jobTitle":"代表"},
 "address":{"@type":"PostalAddress","addressRegion":"秋田県","addressLocality":"由利本荘市","addressCountry":"JP"},
 "sameAs":["https://twitter.com/theOKAMIproject","https://www.youtube.com/@theokamiproject8484","https://note.com/masaka38"]},ensure_ascii=False)

from feeds import latest_html

# ---------- TOP ----------
top=f'''<div class="hero">
<img src="img/t-bike-l.webp" srcset="img/t-bike-s.webp 720w, img/t-bike-l.webp 1280w" sizes="100vw" width="1280" height="853" alt="舞台で自転車に二人乗りする俳優（『月、ミチル』）" fetchpriority="high">
<div class="txt"><div class="wrap">
<h1>演劇の「伝える力」と「向き合う力」を、<br>学校と地域へ。</h1>
<p class="hero-sub">声を出して、からだを動かして、いっしょに笑う。<br>そんな時間を、秋田でつくっています。</p>
<p>秋田県由利本荘市の演劇企画　OKAMI企画</p>
</div></div></div>

<section class="hello-s"><div class="wrap hello">
<img src="img/t-masaka-s.webp" width="720" height="960" alt="OKAMI企画 代表 真坂雅" loading="lazy">
<div>
<p class="en-s">HELLO</p>
<h2>はじめまして、真坂です。</h2>
<p>由利本荘で生まれ育ち、いまは秋田と東京を行き来しながら俳優をしています。</p>
<p>舞台に立つかたわら、学校や保育園、地域の集まりで「演劇であそぶ時間」をつくっています。人前で話すのが苦手な子も、演劇をやったことがない大人も大丈夫。まずは一緒に、声を出してみませんか。</p>
<p class="sign">OKAMI企画 代表／俳優　真坂 雅</p>
<p><a class="more-link" href="about/">プロフィールを見る →</a></p>
</div></div></section>

<section class="strip-s"><div class="wrap"><h2><span class="en">SCENES</span>こんな時間をつくっています</h2></div>
<div class="strip"><figure><img src="img/t-kids-s.webp" alt="小学校で読み聞かせ" loading="lazy"><figcaption>小学校で読み聞かせ</figcaption></figure><figure><img src="img/a02-s.webp" alt="親子で演じる絵本タイム" loading="lazy"><figcaption>親子で演じる絵本タイム</figcaption></figure><figure><img src="img/t-ws-s.webp" alt="声とからだのワークショップ" loading="lazy"><figcaption>声とからだのワークショップ</figcaption></figure><figure><img src="img/t-ehon-s.webp" alt="絵本の読み聞かせ" loading="lazy"><figcaption>絵本の読み聞かせ</figcaption></figure><figure><img src="img/w094-s.webp" alt="朗読劇『齋藤憲三』の上演" loading="lazy"><figcaption>朗読劇『齋藤憲三』</figcaption></figure><figure><img src="img/w098-s.webp" alt="三人芝居『宵待ちの客』" loading="lazy"><figcaption>三人芝居『宵待ちの客』</figcaption></figure></div></section>

<section><div class="wrap">
<h2><span class="en">SERVICE</span>こんなことができます</h2>
<div class="svc3">
<a href="service/#education"><img src="img/t-school-s.webp" alt="学校でのワークショップ" loading="lazy"><div class="b"><span class="n">01</span><h3>学校・園のワークショップと読み聞かせ</h3><p>声とからだを使ったシアターゲームや即興劇、絵本の読み聞かせ。</p></div></a>
<a href="service/#business"><img src="img/t-tsugu-s.webp" alt="朗読劇の上演" loading="lazy"><div class="b"><span class="n">02</span><h3>企業・自治体と組む朗読劇・研修</h3><p>地域ゆかりの人物や歴史を題材にした朗読劇。チームビルディング研修。</p></div></a>
<a href="service/#theater"><img src="img/t-ws-s.webp" alt="市民向けワークショップ" loading="lazy"><div class="b"><span class="n">03</span><h3>地域での公演と市民劇団づくり</h3><p>地域の会場を生かした公演と、年齢・経験を問わない市民劇団の運営。</p></div></a>
</div>
</div></section>

<section><div class="wrap">
<h2><span class="en">NEWS</span>最近のできごと</h2>
<ul class="news">
<li><time datetime="2026-12">2026.12</time><div>
<p><b>秋田3都市巡回ワークショップ「声とからだであそぶ3日間」を開催します。</b></p>
<p class="sub">12月26日（土）にかほ市・仁賀保勤労青少年ホーム／27日（日）由利本荘市文化交流館カダーレ／28日（月）秋田市西部市民サービスセンター ウェスター<br>
演劇・声と歌唱・ダンスのワークショップ。1コマ500円、60歳以上無料。事前申込なしの当日参加もできます。<br>
お申し込み：<a href="https://forms.gle/RhtjmK8HGqK4s8sL9" rel="noopener">https://forms.gle/RhtjmK8HGqK4s8sL9</a><br>
秋田県「文化による地域の元気創出事業費補助金」採択事業<br>
後援：秋田市、秋田市教育委員会、にかほ市教育委員会、由利本荘市、由利本荘市教育委員会、秋田魁新報社</p></div></li>
<li><time datetime="2026-11">2026.11</time><div>
<p>真坂が代表を務める由利本荘市民劇団を立ち上げる会が、道の駅岩城「アキタウミヨコ」で『アキタウミヨコお座敷シアター』を上演しました。</p></div></li>
<li><time datetime="2026-10">2026.10</time><div>
<p>第一学院高等学校 秋田キャンパスの「夢授業」で、ノアノオモチャバコの寺戸隆之とともに演劇ワークショップを行いました。演劇サークルの生徒の皆さんからの依頼で実現しました。</p>
<p class="sub"><a href="https://www.daiichigakuin.ed.jp/campus/akita/blog/84701/" rel="noopener">第一学院高等学校 秋田キャンパスブログ</a></p></div></li>
</ul>
<details class="more"><summary>もっと見る（ほか7件）</summary><ul class="news">
<li><time datetime="2026-09">2026.9</time><div>
<p>由利本荘市の子育て支援施設「こどもプラザあおぞら」で、親子向けの体験型読み聞かせ「おやこであそぼう！演じる絵本タイム」の講師を務めました。</p>
<p class="sub"><a href="https://www.city.yurihonjo.lg.jp/1000003/1007703/1007691/1013853.html" rel="noopener">由利本荘市ホームページ</a></p></div></li>
<li><time datetime="2026-08">2026.8</time><div>
<p>あきた若者サポートステーション（厚生労働省事業）の特別企画「コミュニケーションワークショップ」で講師を務めました。ゲームを通して参加者同士で場を共有し、人と関わることに慣れるプログラムです。</p>
<p class="sub"><a href="https://saposuteakita.com/news/20260727/5749/" rel="noopener">あきた若者サポートステーション</a></p></div></li>
<li><time datetime="2026-08">2026.8</time><div>
<p>ノアノオモチャバコとの共同企画、三人芝居『宵待ちの客』を東京・中野（7月26日）と金沢（8月9日）で上演しました。金沢公演は「金沢ナイトミュージアム2026」参加企画です。</p>
<p class="sub"><a href="https://www.sakigake.jp/news/article/20260824AK0006/" rel="noopener">秋田魁新報</a></p></div></li>
<li><time datetime="2026-04">2026.4</time><div>
<p>TDK株式会社主催『朗読劇 齋藤憲三～たとえ どんなに 困難でも～』を東京・中野、秋田・にかほで上演しました。</p>
<p class="sub"><a href="https://www.yomiuri.co.jp/local/akita/news/20260404-GYTNT00378/" rel="noopener">読売新聞</a>／<a href="https://www.sakigake.jp/news/article/20260405AK0025/" rel="noopener">秋田魁新報</a></p></div></li>
<li><time datetime="2026-03">2026.3</time><div>
<p>齋彌酒造店の座敷で『ゆりほんじょう絵本シアター』を開催しました。</p>
<p class="sub"><a href="https://www.sakigake.jp/news/article/20260316AK0011/" rel="noopener">秋田魁新報</a></p></div></li>
<li><time datetime="2026-12">2026.12</time><div>
<p>OKAMI企画のホームページを新しくしました。</p></div></li>
<li><time datetime="2026-12">2026.12</time><div>
<p>由利本荘市民劇団を立ち上げる会のホームページを新しくしました。</p>
<p class="sub"><a href="{YACT}">{YACT}</a></p></div></li>
</ul></details>
</div></section>

<section class="cont-s"><div class="wrap">
<h2><span class="en">CONTENTS</span>聴く・読む・観る</h2>
<p class="sub-lead">ラジオ、note、YouTubeで、現場のことや考えていることを発信しています。</p>
<div class="cards"><a class="card" href="https://www.youtube.com/watch?v=sWQrahlz0bo" rel="noopener"><img src="img/c-yt-sWQrahlz0bo.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">聴く</span><h3>よそみラジオ 第10回「教えるというより、一緒にやってみる。」</h3><p>絵本交換会、高校の夢授業、0〜3歳の親子との演劇体験。まったく違う3つの現場に共通していたこと。</p></div></a><a class="card" href="https://note.com/masaka38/n/nea07fcedd687" rel="noopener"><img src="img/c-note-nea07fcedd687.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">読む</span><h3>母校の小学校で、演劇をやった。半年間、ぜんぶ本気で。</h3><p>移転が決まった母校・鶴舞小学校で、全学年と過ごした半年間の記録。</p></div></a><a class="card" href="https://www.youtube.com/watch?v=OmAODeZczSk" rel="noopener"><img src="img/c-yt-OmAODeZczSk.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">観る</span><h3>目の前の反応を見ながら進めていく時間について。</h3><p>0〜3歳の子どもたちと保護者の方との、絵本を使った演劇体験の話。</p></div></a></div>
<p style="margin-top:18px"><a class="more-link" href="contents/">ほかのコンテンツも見る →</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2><span class="en" style="color:#E7A39D">YURIHONJO CITIZENS' THEATER</span>由利本荘市民劇団を立ち上げる会</h2>
<p>真坂が代表を務める市民劇団です。年齢も演劇経験も問いません。</p>
<p style="margin-top:22px"><a class="btn" href="{YACT}">会のホームページへ</a></p>
</div></section>

<section class="stats-s"><div class="wrap">
<h2><span class="en">RECORD</span>数字で見るOKAMI企画</h2>
<ul class="stats">
<li><b>2013<small>年</small></b><span>設立</span></li>
<li><b>4<small>年連続</small></b><span>秋田県の助成に採択<br>（2023〜2026年度）</span></li>
<li><b>9<small>施設</small></b><span>小・中・高校、保育園・幼稚園、<br>子育て支援施設、図書館</span></li>
<li><b>約300<small>名</small></b><span>朗読劇『齋藤憲三』来場<br>（東京・秋田の2会場）</span></li>
</ul></div></section>

<section><div class="wrap" style="text-align:center">
<h2 style="margin-bottom:14px">ご依頼・ご相談</h2>
<p>ワークショップや公演のご依頼、朗読劇・研修のご相談など、お気軽にどうぞ。<br>「こんなことできる？」というご相談だけでも大歓迎です。</p>
<p style="margin-top:10px"><b>料金の目安：60分 1万円〜</b>（税込・交通費別途）<br><span style="font-size:14px;color:var(--ink-2)">ご予算に応じてご相談ください</span></p>
<p style="margin-top:22px"><a class="btn" href="contact/">お問い合わせ</a></p>
</div></section>
'''
page('', 'OKAMI企画｜秋田県由利本荘市の演劇企画（ワークショップ・朗読劇・公演）',
 '秋田県由利本荘市出身の俳優・真坂雅が代表を務める演劇企画です。学校・園での演劇ワークショップと読み聞かせ、企業・自治体と組む朗読劇、地域での公演と市民劇団づくりを行っています。',
 top, extra_head=f'<script type="application/ld+json">{ORG}</script>\n<script type="application/ld+json">'+json.dumps([{'@context': 'https://schema.org', '@type': 'Event', 'name': '声とからだであそぶ3日間（にかほ市）', 'startDate': '2026-12-26', 'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'location': {'@type': 'Place', 'name': '仁賀保勤労青少年ホーム', 'address': {'@type': 'PostalAddress', 'addressLocality': 'にかほ市', 'addressRegion': '秋田県', 'addressCountry': 'JP'}}, 'description': '演劇・声と歌唱・ダンスのワークショップ。1コマ500円、60歳以上無料。事前申込なしの当日参加もできます。', 'offers': {'@type': 'Offer', 'price': '500', 'priceCurrency': 'JPY', 'url': 'https://forms.gle/RhtjmK8HGqK4s8sL9', 'availability': 'https://schema.org/InStock'}, 'organizer': {'@type': 'Organization', 'name': 'OKAMI企画', 'url': 'https://theokamiproject-web.github.io/'}, 'image': ['https://theokamiproject-web.github.io/img/og-2026b.jpg']}, {'@context': 'https://schema.org', '@type': 'Event', 'name': '声とからだであそぶ3日間（由利本荘市）', 'startDate': '2026-12-27', 'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'location': {'@type': 'Place', 'name': '由利本荘市文化交流館カダーレ', 'address': {'@type': 'PostalAddress', 'addressLocality': '由利本荘市', 'addressRegion': '秋田県', 'addressCountry': 'JP'}}, 'description': '演劇・声と歌唱・ダンスのワークショップ。1コマ500円、60歳以上無料。事前申込なしの当日参加もできます。', 'offers': {'@type': 'Offer', 'price': '500', 'priceCurrency': 'JPY', 'url': 'https://forms.gle/RhtjmK8HGqK4s8sL9', 'availability': 'https://schema.org/InStock'}, 'organizer': {'@type': 'Organization', 'name': 'OKAMI企画', 'url': 'https://theokamiproject-web.github.io/'}, 'image': ['https://theokamiproject-web.github.io/img/og-2026b.jpg']}, {'@context': 'https://schema.org', '@type': 'Event', 'name': '声とからだであそぶ3日間（秋田市）', 'startDate': '2026-12-28', 'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'location': {'@type': 'Place', 'name': '秋田市西部市民サービスセンター ウェスター', 'address': {'@type': 'PostalAddress', 'addressLocality': '秋田市', 'addressRegion': '秋田県', 'addressCountry': 'JP'}}, 'description': '演劇・声と歌唱・ダンスのワークショップ。1コマ500円、60歳以上無料。事前申込なしの当日参加もできます。', 'offers': {'@type': 'Offer', 'price': '500', 'priceCurrency': 'JPY', 'url': 'https://forms.gle/RhtjmK8HGqK4s8sL9', 'availability': 'https://schema.org/InStock'}, 'organizer': {'@type': 'Organization', 'name': 'OKAMI企画', 'url': 'https://theokamiproject-web.github.io/'}, 'image': ['https://theokamiproject-web.github.io/img/og-2026b.jpg']}],ensure_ascii=False)+'</script>\n')

# ---------- ABOUT ----------
about=f'''<div class="page-h"><div class="wrap"><p class="eyebrow">ABOUT</p><h1>代表・事務所紹介</h1></div></div>
<section><div class="wrap lead">
<h2 style="font-size:clamp(22px,3.4vw,30px)">「演劇」は劇場の中だけのものではない。</h2>
<p>私はこれまで、東京と秋田で多くの舞台をつくってきました。演劇の力が発揮されるのは、スポットライトの下だけではありません。</p>
<p>「伝える力」は、人前で話す場面で力になります。<br>「相手を受け入れる力」は、教室や職場のチームワークを高めます。<br>「声を出す喜び」は、年齢を問わず、人を元気にします。</p>
<p>演劇が持つこの力を、ふるさと秋田の学校と地域に届けたいと考え、秋田での事業を始めることにしました。</p>
<p>OKAMI企画は、物語の力でふるさと秋田を魅力的にしていきます。</p>
</div></section>
<section><div class="wrap">
<h2><span class="en">PROFILE</span>代表プロフィール</h2>
<div class="prof">
<img src="../img/t-masaka-s.webp" alt="OKAMI企画 代表 真坂雅" loading="lazy">
<div>
<h3>OKAMI企画 代表／俳優　真坂 雅<span style="font-size:14px;color:var(--mute);margin-left:8px">Masaka Miyabi</span></h3>
<p>秋田県由利本荘市出身。横浜国立大学 教育人間科学部卒業（第一種教員免許・理科）。マグカルパフォーミングアーツアカデミー（塾長 横内謙介）を経て、秋田と東京を行き来する俳優・プロデューサー。演劇カンパニー ノアノオモチャバコ所属、株式会社CLEO 提携。由利本荘市民劇団を立ち上げる会 代表。</p>
<p>あきた芸術劇場ミルハスでの公演、TDK株式会社と組んだ朗読劇の企画・製作、生駒里奈氏出演作の企画・製作、金沢の酒蔵を題材にした三人芝居『宵待ちの客』の企画など、県内外で舞台をつくっている。</p>
<p>地域の小・中・高校、保育園、子育て支援施設、図書館での演劇ワークショップや読み聞かせも続けている。乳幼児から高齢者まで、相手に合わせたプログラムをつくる。</p>
<p>ポッドキャスト<a href="https://open.spotify.com/show/6Y01lRiqQy7P388id684Ou" rel="noopener">『真坂雅のよそみラジオ』（Spotify）</a>や<a href="https://note.com/masaka38" rel="noopener">note</a>、<a href="https://www.instagram.com/m_lucky_strike/" rel="noopener">Instagram</a>でも発信している。</p>
</div></div>
</div></section>
<section><div class="wrap">
<h2><span class="en">STAGE</span>俳優としての歩み</h2>
<p class="skills-lead">東京の小劇場から秋田のホールまで、舞台に立ち続けてきました。郷土の人物を演じる朗読劇から、酒蔵の歴史を描く三人芝居まで。地域の物語を「自分の声とからだ」で届けることが、ワークショップや研修の土台になっています。</p>
<figure class="stage-ph"><img src="../img/w098-s.webp" width="720" height="480" alt="三人芝居『宵待ちの客』の舞台（真坂雅 出演）" loading="lazy"></figure>
<h3 style="margin:28px 0 8px;font-size:18px">舞台（主な出演）</h3><ul class="media"><li><time>2026</time><div><span class="src">ノアノオモチャバコ20周年公演（劇場MOMO／あきた芸術劇場ミルハス）</span>『ノア版 桜の花ざかり』 脚本・演出 寺戸隆之 ／ 東京7ステージ・489名 ／ <a href="https://www.crank-in.net/stage/play/191193/1" rel="noopener">クランクイン！</a></div></li><li><time>2026</time><div><span class="src">三人芝居（劇場MOMO／金沢）</span><a href="../works/#yoimachi">『宵待ちの客』</a> 全3公演・112名、金沢2公演満席 ／ <a href="https://www.sakigake.jp/news/article/20260824AK0006/" rel="noopener">秋田魁新報</a></div></li><li><time>2026</time><div><span class="src">TDK創業90周年記念 朗読劇（劇場MOMO／にかほ）</span><a href="../works/#saito">『齋藤憲三 ～たとえ どんなに 困難でも～』</a> 2会場・約300名 ／ <a href="https://www.yomiuri.co.jp/local/akita/news/20260404-GYTNT00378/" rel="noopener">読売新聞</a>・<a href="https://www.sakigake.jp/news/article/20260405AK0025/" rel="noopener">秋田魁新報</a></div></li><li><time>2026</time><div><span class="src">鹿角市文化の杜交流館コモッセ 開館10周年記念</span>市民参加型ミュージカル『１９・２０ 〜まつり囃子が聞こえたら〜』 ／ <a href="https://note.com/masaka38/n/nfde2d0d2445d" rel="noopener">本人のnote</a></div></li><li><time>2025</time><div><span class="src">ノアノオモチャバコ（劇場MOMO／あきた芸術劇場ミルハス）</span>『ノア版 小さなアナタ』 原案 イプセン ／ 主人公の夫婦役（秋田魁新報 2025年11月24日 文化欄で紹介）</div></li><li><time>2025</time><div><span class="src">二人芝居（由利本荘市）</span><a href="../works/#michiru">『月、ミチル』</a> 西目中学校 少年式でも上演</div></li><li><time>2025</time><div><span class="src">TDK共催 朗読劇（東京・竹芝／にかほ／由利本荘）</span><a href="../works/#shirase">『TSUGUBAで語り継ぐ 朗読劇 白瀬矗』</a> 3会場4公演 ／ <a href="https://shakoba.com/all/3556/" rel="noopener">SHAKOBA</a></div></li><li><time>2024</time><div><span class="src">ノアノオモチャバコ（劇場MOMO／秋田市 旧松倉家住宅 米蔵）</span>『ノア版 さくらんぼ畑』 原作 チェーホフ</div></li><li><time>2024</time><div><span class="src">秋田で育てる演劇プロジェクト（東京／仙北市）</span><a href="../works/#tatsuko">『辰子姫 弐』</a> 生駒里奈氏と共演 ／ <a href="https://natalie.mu/stage/news/585098" rel="noopener">ステージナタリー</a></div></li><li><time>2024</time><div><span class="src">秋田で育てる演劇プロジェクト（由利本荘市 カダーレ）</span><a href="../works/#otogi">『あきた朗読おとぎ芝居』</a> 生駒里奈氏と共演 ／ <a href="https://web.akita-townjoho.jp/25cities/kenou/yurihonjo/20240527-akitaroudokuotogishibai/" rel="noopener">あきたタウン情報</a></div></li></ul><details class="more"><summary>もっと見る（2023年以前の出演 8本）</summary><ul class="media"><li><time>2023</time><div><span class="src">ノアノオモチャバコ（劇場HOPE／あきた芸術劇場ミルハス）</span>『ノア版 野鴨』 原作 イプセン</div></li><li><time>2023</time><div><span class="src">北とぴあ ペガサスホール</span>『熱海殺人事件』 作 つかこうへい</div></li><li><time>2022</time><div><span class="src">ノアノオモチャバコ（テアトルBONBON）</span>『コノマチノナマエハ？』</div></li><li><time>2021</time><div><span class="src">ノアノオモチャバコ（テアトルBONBON）</span>『納豆事変』</div></li><li><time>2021</time><div><span class="src">神奈川芸術劇場 大スタジオ</span>『ヨコハマ・ヤタロウ 望郷編』 作 佃典彦／演出 中山朋文</div></li><li><time>2021</time><div><span class="src">日本青年館ホール</span>舞台『スマホを落としただけなのに』 原作 志駕晃／作・演出 横内謙介（扉座）</div></li><li><time>2020</time><div><span class="src">ザ・スズナリ</span>『YOU'LL WALK NEVER ALONE』 作・演出 大野ユウジ（青春事情）</div></li><li><time>2020</time><div><span class="src">野外独り芝居（千秋公園 二の丸／本荘公園）</span>『捨て犬の報酬』</div></li></ul></details><h3 style="margin:28px 0 8px;font-size:18px">映像・CM・ナレーション</h3><ul class="media"><li><time>2025</time><div><span class="src">VP</span>経済産業省 リクルート動画 メインキャスト</div></li><li><time>2024</time><div><span class="src">映画</span>『蠱惑の瞳 Allure』 監督 花堂純次</div></li><li><time>―</time><div><span class="src">CM</span>株式会社スリーシェイク『BOSCH』</div></li><li><time>―</time><div><span class="src">ナレーション</span>EDWIN『ブルーくんと行く 東北ジーパン旅』</div></li><li><time>―</time><div><span class="src">DVD</span>『結婚差別』 主演</div></li></ul><h3 style="margin:28px 0 8px;font-size:18px">若い俳優の場をつくる</h3><ul class="media"><li><time>2022</time><div><span class="src">主催（スタジオHIKARI・横浜）</span>「ヨコハマ学生演劇フェス’22 -U25 in YOKOHAMA-」</div></li><li><time>2021</time><div><span class="src">主催（スタジオHIKARI・横浜）</span>「ヨコハマ学生演劇フェス2021」</div></li></ul>
<p style="margin-top:16px"><a href="../works/">すべての出演・制作実績を見る →</a></p>
</div></section>
<section><div class="wrap">
<h2><span class="en">SKILLS</span>できること</h2>
<p class="skills-lead">「演劇」と聞くと舞台の上の話に思えますが、実際の仕事の多くは、教室や園、会議室、地域の会場でおこなっています。これまでの実績から、お手伝いできることを6つにまとめました。</p>
<div class="skills">
<div><b>地域の人物や歴史を、上演できる作品にする</b><span>郷土の偉人や地元の物語を題材に、台本づくりから上演までを手がけます。朗読劇（台本を手に持って読み演じる劇）なら大きな舞台装置がいらず、ホールや図書館、酒蔵でも上演できます。</span><small>実績：朗読劇『齋藤憲三』2会場・約300名来場／朗読劇『白瀬矗』3会場4公演／『宵待ちの客』全3公演・金沢2公演満席</small></div>
<div><b>子どもが「声とからだ」で表現する時間をつくる</b><span>ゲーム感覚で、声を出す・体を動かす・相手とやりとりするプログラムです。人前で話すのが苦手な子も参加しやすい内容にしています。授業や行事の時間に合わせて組み立てます。</span><small>実績：鶴舞小学校（2025年・全4回、1〜6年生の読み聞かせと演技体験）、西目中学校 少年式演劇公演、第一学院高等学校「夢授業」</small></div>
<div><b>絵本を「演じて」読む</b><span>声色や動き、小道具を使い、絵本の世界に入り込めるように読みます。乳幼児と保護者が一緒に楽しめる形にもできます。</span><small>実績：こどもプラザあおぞら、保育園・幼稚園・こども園、岩城図書館、『ゆりほんじょう絵本シアター』</small></div>
<div><b>人と関わる力を育てる研修</b><span>台本のない即興のやりとり（インプロ）を使い、「話す・聞く・相手を受け止める」を体験しながら練習します。正解のない場で動けるようになることがねらいです。</span><small>実績：あきた若者サポートステーション コミュニケーションワークショップ</small></div>
<div><b>公演やイベントを、一から形にする</b><span>会場・出演者の手配、助成金や後援の申請、チラシなどの告知、当日の運営まで、まとめて引き受けます。</span><small>実績：秋田県の助成を4年連続で採択（2023〜2026年度）／生駒里奈氏出演作の企画・製作／TDK株式会社との朗読劇</small></div>
<div><b>地域に、演劇の「場」をつくる</b><span>年齢も経験も問わない市民劇団を運営し、道の駅や酒蔵の座敷など、身近な場所での上演を続けています。</span><small>実績：由利本荘市民劇団を立ち上げる会（代表）／道の駅岩城『アキタウミヨコお座敷シアター』</small></div>
</div></div></section>
<section><div class="wrap">
<h2><span class="en">OVERVIEW</span>事務所概要</h2>
<dl class="tbl">
<dt>屋号</dt><dd>OKAMI企画（オカミキカク）</dd>
<dt>代表者</dt><dd>真坂 雅</dd>
<dt>設立</dt><dd>2013年12月1日</dd>
<dt>所在地</dt><dd>秋田県由利本荘市</dd>
<dt>事業内容</dt><dd><ul><li>学校・園での演劇ワークショップと読み聞かせ</li><li>企業・自治体と組む朗読劇・研修の企画制作</li><li>地域での公演と市民劇団づくり</li></ul></dd>
<dt>お問い合わせ</dt><dd><a href="mailto:{MAIL}">{MAIL}</a>（<a href="../contact/">お問い合わせページ</a>もご利用ください）</dd>
</dl>
</div></section>
'''
page('about/','代表・事務所紹介｜OKAMI企画','OKAMI企画 代表・真坂雅のプロフィールと事務所概要。秋田県由利本荘市出身の俳優・プロデューサーとして、秋田と東京で舞台をつくっています。',about)

# ---------- SERVICE ----------
def sector(id,num,title,en,catch,items,rec,img,alt,rev=False):
    lis=''.join(f'<li>{i}</li>' for i in items)
    return f'''<section id="{id}"><div class="wrap"><div class="sector{' rev' if rev else ''}">
<div class="ph"><img src="../img/{img}" alt="{alt}"{"" if id=="education" else ' loading="lazy"'}></div>
<div><span class="num">SECTOR {num}</span>
<h2 style="margin:4px 0 2px">{title}</h2><span class="en">{en}</span>
<p class="catch">{catch}</p>
<ul>{lis}</ul>
<p class="rec"><b>主な実績</b><br>{rec}</p>
</div></div></div></section>'''
svc='''<div class="page-h"><div class="wrap"><p class="eyebrow">SERVICE</p><h1>事業案内</h1></div></div>
'''+sector('education','01','学校・園のワークショップと読み聞かせ','Education','「表現する楽しさに、子どものうちに出会う」',
 ['<b>演劇ワークショップ</b>：声とからだを使ったシアターゲーム、即興劇、発表づくり','<b>読み聞かせ</b>：絵本の読み聞かせ、朗読劇'],
 '由利本荘市教育委員会（学校ワークショップ）、西目中学校 少年式演劇公演、第一学院高等学校 秋田キャンパス（夢授業 2026年）、こどもプラザあおぞら（親子向け「演じる絵本タイム」2026年）、本荘保育園、若草幼稚園、本荘中央こども園、鳥海保育園、岩城図書館',
 't-kids-s.webp','園児に絵本を読み聞かせる様子')+\
sector('business','02','企業・自治体と組む朗読劇・研修','Business &amp; Community','「地域の歴史と人を、舞台で伝える」',
 ['<b>朗読劇の企画・製作</b>：地域ゆかりの人物や歴史を題材にした朗読劇','<b>研修</b>：チームビルディング、コミュニケーション研修（インプロ）'],
 'TDK株式会社 朗読劇『白瀬矗』『齋藤憲三 ～たとえ どんなに 困難でも～』、あきた若者サポートステーション コミュニケーションワークショップ（2026年）、TDK寮内図書室での演劇イベント、にかほ市教育委員会（朗読劇監修）',
 't-roudoku-s.webp','朗読劇の上演',True)+\
sector('theater','03','地域での公演と市民劇団づくり','Theater','「街を劇場に。地元に演劇の場をつくる」',
 ['<b>公演の企画・製作</b>：地域の会場を生かした演劇公演','<b>ワークショップ</b>：年齢・経験を問わない市民向けワークショップ',f'<b>市民劇団づくり</b>：<a href="{YACT}">由利本荘市民劇団を立ち上げる会</a>（真坂が代表）の運営'],
 '秋田3都市巡回ワークショップ「声とからだであそぶ3日間」（2026年）、ノアノオモチャバコとの共同企画『宵待ちの客』（2026年、東京・金沢）、OKAMI the 18th『たんとかだっていってけれ』（2023年）、OKAMI the 17th『ばっこかだっていってけれ』（2022年）、『秋田で育てる演劇プロジェクト』生駒里奈氏出演作の企画・製作',
 't-nishime-stage-s.webp','中学校の体育館での演劇公演')+'''
<section id="price"><div class="wrap">
<h2><span class="en">PRICE &amp; TARGET</span>料金と対象</h2>
<dl class="tbl">
<dt>料金の目安</dt><dd><b style="font-size:20px;color:var(--red)">60分 1万円〜</b>（税込）<br>交通費は別途いただきます。ご予算に応じて内容を組み立てます。まずはご予算の上限をお知らせください。</dd>
<dt>対象</dt><dd>乳幼児から高齢者まで。親子、児童・生徒、教職員、企業の社員、地域の方など、相手に合わせてプログラムをつくります。</dd>
<dt>会場</dt><dd>学校の教室・体育館、園のホール、図書館、公民館、会議室、店舗の座敷など。舞台設備は必要ありません。</dd>
</dl>
</div></section>
<section id="flow"><div class="wrap">
<h2><span class="en">FLOW</span>ご依頼の流れ</h2>
<ol class="flow">
<li><b>お問い合わせ</b><span>メールでご連絡ください。ご希望の内容・時期・対象・人数・ご予算など、決まっている範囲で構いません。</span></li>
<li><b>打ち合わせ</b><span>お電話または訪問で、ねらいや会場の条件をうかがいます。</span></li>
<li><b>ご提案・お見積もり</b><span>プログラム案と費用をお送りします。内容と費用にご納得いただいてから確定します。</span></li>
<li><b>準備</b><span>当日の流れ、会場の配置、必要な物を確認します。チラシなど告知物の制作もご相談ください。</span></li>
<li><b>実施</b><span>ワークショップ・読み聞かせ・公演を行います。</span></li>
<li><b>ふりかえり</b><span>ご感想をうかがい、次回に生かします。報告書用の記録の提供もご相談ください。</span></li>
</ol>
</div></section>
<section class="band"><div class="wrap">
<h2>ご依頼・ご相談はこちら</h2>
<p>内容・人数・ご予算に合わせてご提案します。「まずは話を聞いてみたい」段階でも大歓迎です。</p>
<p style="margin-top:22px"><a class="btn" href="../contact/">お問い合わせ</a></p>
</div></section>'''
page('service/','事業案内｜OKAMI企画','学校・園での演劇ワークショップと読み聞かせ、企業・自治体と組む朗読劇・研修、地域での公演と市民劇団づくり。OKAMI企画の3つの事業をご紹介します。',svc)

# ---------- WORKS ----------
META=json.load(open(os.path.join(B,'meta.json')))
LB_HEAD='<script src="../lightbox.js" defer></script>\n'

def fig(name,alt,kind):
    sw,sh=META[name]['s']
    return (f'<a class="{kind}" href="../img/{name}-l.webp" data-lb style="--ar:{sw/sh:.4f}">'
            f'<img src="../img/{name}-s.webp" width="{sw}" height="{sh}" alt="{alt}" loading="lazy" decoding="async"></a>')

def gallery(names,alt):
    if not names: return ''
    return '<div class="jg">'+''.join(fig(n,alt,'ph') for n in names)+'</div>'

def prod(id,yr,title,desc,flyers=(),photos=(),credits='',extra=()):
    fl=''.join(fig(n,f'{title} チラシ','fl') for n in flyers)
    cr=f'<details class="credits"><summary>出演・スタッフ</summary><p>{credits}</p></details>' if credits else ''
    ex=''.join(f'<h4 class="sub-h">{h}</h4>'+gallery(ns,f'{title} {h}') for h,ns in extra)
    cnt=len(flyers)+len(photos)+sum(len(n) for _,n in extra)
    return f'''<article class="pr" id="{id}">
<div class="pr-head"><div class="pr-txt"><span class="yr">{yr}</span><h3>{title}</h3><p>{desc}</p>{cr}<p class="cnt">写真・チラシ {cnt}点（クリックで拡大）</p></div>
<div class="fls">{fl}</div></div>
{gallery(photos,title)}{ex}
</article>'''

W=lambda a,b:[f'w{i:03d}' for i in range(a,b+1)]
PRODS=[
 prod('yoimachi','2026','おかみとのあ（OKAMI企画×ノアノオモチャバコ）三人芝居『宵待ちの客』','創業1628年、金沢の酒蔵「やちや酒造」の歴史を題材にした三人芝居。2026年7月26日 劇場MOMO（東京・中野）、8月9日 白鷺美術（金沢市）。金沢公演は「金沢ナイトミュージアム2026」参加企画で、観客がやちや酒造の日本酒を味わいながら観る形で上演。全3公演・来場112名、金沢2公演は満席。<br><a href="https://www.sakigake.jp/news/article/20260824AK0006/" rel="noopener">秋田魁新報</a>',
   ['w092'],['w098','w099','w100','w101','w102','w103'],'脚本・演出：寺戸隆之（ノアノオモチャバコ）／出演：砂田桃子（扉座）、丸山穂葉（Office8次元）、真坂 雅（OKAMI企画）／企画：OKAMI企画×ノアノオモチャバコ'),
 prod('saito','2026','TDK創業90周年記念公演『朗読劇 齋藤憲三 ～たとえ どんなに 困難でも～』','TDK創業者・齋藤憲三の半生と、就職活動に悩む現代の学生を重ねた朗読劇。2026年3月29日 劇場MOMO（東京・中野、プレビュー公演）、4月4日 TDK歴史みらい館（秋田県にかほ市、リニューアルオープン記念）。2会場で約300名が来場。<br><a href="https://www.yomiuri.co.jp/local/akita/news/20260404-GYTNT00378/" rel="noopener">読売新聞</a>／<a href="https://www.sakigake.jp/news/article/20260405AK0025/" rel="noopener">秋田魁新報</a>',
   ['w090'],['w093','w094','w095','w096','w097'],'脚本・演出：寺戸隆之（ノアノオモチャバコ）／出演：真坂 雅（OKAMI企画）、小麦、太田英梨花、北川雅一／企画・製作：OKAMI企画／主催：TDK株式会社'),
 prod('michiru','2025','OKAMI企画2025年度秋田公演『月、ミチル』','2025年11月8日　ロックバー HOUNDS（由利本荘市）。同月、第60回西目中学校少年式でも上演。',
   ['w001','t-michiru-back'],['t-bike','t-nishime-stage','t-nishime-hall'],
   '脚本：伊岡森 愛／演出：寺戸隆之（ノアノオモチャバコ）／出演：真坂 雅（OKAMI企画）、眞庭美和（ノアノオモチャバコ）'),
 prod('shirase','2025','TDK株式会社共催『TSUGUBAで語り継ぐ 朗読劇 白瀬矗』','にかほ市金浦出身で、日本人として初めて南極探検を率いた白瀬矗を題材にした朗読劇。TDKの「まちの企業寮TSUGUBA」から次の世代へ物語を継ぐ地域振興事業。2025年2月22日 SHAKOBA HALL（東京・竹芝、試演会）、3月1日 TSUGUBA LIBRARY（にかほ市・2回）、3月2日 雪の茅舎Club（由利本荘市）の3会場4公演。<br><a href="https://shakoba.com/all/3556/" rel="noopener">SHAKOBA イベント紹介</a>',
   ['w003','t-shirase-flyer'],['t-tsugu'],'脚本・演出：寺戸隆之（ノアノオモチャバコ）／出演：真坂 雅（OKAMI企画／ノアノオモチャバコ）、小麦、北川雅一／共催：TDK株式会社、OKAMI企画／後援：にかほ市教育委員会'),
 prod('tatsuko','2024','秋田で育てる演劇プロジェクト『辰子姫 弐』','OKAMI企画×生駒里奈。2024年8月3・4日 劇場MOMO（東京）、8月9〜11日 coffee&amp;gallery zawazawa・仙北市民会館ホール（秋田県仙北市）。<br><a href="https://natalie.mu/stage/news/585098" rel="noopener">ステージナタリー</a>',['w004']),
 prod('otogi','2024','秋田で育てる演劇プロジェクト『あきた朗読おとぎ芝居』','OKAMI企画×生駒里奈。2024年4月12〜14日 由利本荘市文化交流館カダーレ 市民活動室。<br><a href="https://web.akita-townjoho.jp/25cities/kenou/yurihonjo/20240527-akitaroudokuotogishibai/" rel="noopener">あきたタウン情報</a>／<a href="https://www.city.yurihonjo.lg.jp/1001506/1001553/1001598/1007671/1010090.html" rel="noopener">広報ゆりほんじょう 市長コラム（2024年5月15日号）</a>',
   ['w005'],[],'出演：生駒里奈、小麦、真坂雅（OKAMI企画／ノアノオモチャバコ）、眞庭美和（ノアノオモチャバコ）、三澤さき／脚本・演出：寺戸隆之（ノアノオモチャバコ）'),
 prod('tanto','2023','OKAMI the 18th 短編演劇集『たんとかだっていってけれ』','2023年7月7〜9日　由利本荘市文化交流館カダーレ 市民活動室。オーディションで選ばれた秋田の俳優とつくった3つの短編演劇集。',
   ['w006','w007'],W(8,27),'脚本：dasuka／伊岡森愛（重惑[omowaku]）／寺戸隆之（ノアノオモチャバコ）　演出：寺戸隆之　主催：たんとかだっていってけれ製作委員会　共催：一般社団法人カダーレ文化芸術振興会　後援：由利本荘市／秋田魁新報社／ノアノオモチャバコ'),
 prod('bakko','2022','OKAMI the 17th in AKITA 2022『ばっこかだっていってけれ』','2022年11月22・23日　由利本荘市ボートプラザアクアパル。『月、ミチル』『朗読版 ハルノコウシン』『捨て犬の報酬』の3作品を上演。',
   ['w028','w029'],['w030'],'出演：清水川千紘（劇団民藝）、山中りさ子、真坂雅（OKAMI企画）　演出：寺戸隆之（ノアノオモチャバコ）',
   [('ワークショップの様子',W(31,37))]),
 prod('cymbeline','2020','OKAMI the 15th 欣喜雀躍新春公演『Cymbeline－シンベリン－』','2020年1月18・19日　神奈川県立青少年センター スタジオHIKARI。主催：神奈川県、OKAMI企画。',
   ['w038','w039'],W(40,54),'作：ウィリアム・シェイクスピア　脚色：波田野淳紘（劇団820製作所）　演出：中山朋文（theater 045 syndicate）'),
 prod('shibaraku','2019','OKAMI the 13th『SHIBARAKU』','あなたと笑っていたいツアー2019。横浜 The CAVE（9月19〜21日）、秋田 セリオンポートシアター、Lounge Bar Happy-Dream（9月27〜29日）。',
   ['w055'],[],'原案：イケマスハルユキ　脚色・演出：寺戸隆之（ノアノオモチャバコ）'),
 prod('okamusical','2018','OKAMUSICAL『セントボーイズ』','2018年12月21〜24日　The CAVE（横浜）。脚本・演出：真坂 雅。作詞・作曲：the onett。',
   [],W(56,69)),
 prod('uragoi','2018','OKAMI the 12th 短編演劇集『うらごい』','2018年9月12日　劇場HOPE。『MARS』『月、ミチル』『捨て犬の報酬』を上演。',
   ['w070','w071'],W(72,76)),
 prod('saint','2017','OKAMI the 10th ラストクリスマス公演『セントボーイズ』','2017年12月23日　OKAMI空間（横浜国立大学 大学会館裏・半屋外特設ステージ）。脚本・演出：真坂 雅。',
   ['w077','w078'],W(79,89)),
]
ACT=gallery(['t-school','t-kids','t-ehon','t-ws','t-roudoku'],'学校・地域での活動')
toc=''.join(f'<a href="#{i}">{y}　{t}</a>' for i,y,t in [
 ('yoimachi','2026','宵待ちの客'),('saito','2026','齋藤憲三'),
 ('michiru','2025','月、ミチル'),('shirase','2025','白瀬矗'),('tatsuko','2024','辰子姫 弐'),('otogi','2024','あきた朗読おとぎ芝居'),
 ('tanto','2023','たんとかだっていってけれ'),('bakko','2022','ばっこかだっていってけれ'),('cymbeline','2020','シンベリン'),
 ('shibaraku','2019','SHIBARAKU'),('okamusical','2018','セントボーイズ'),('uragoi','2018','うらごい'),('saint','2017','セントボーイズ')])

works='''<div class="page-h"><div class="wrap"><p class="eyebrow">WORKS</p><h1>実績・取引先</h1></div></div>
<section><div class="wrap">
<h2><span class="en">GRANTS</span>公的支援・助成採択</h2>
<div class="grants"><ul>
<li>秋田県「文化による地域の元気創出事業費補助金」採択（2026年度・秋田3都市巡回ワークショップ）</li>
<li>秋田県文化助成事業 採択（2023年、2024年、2025年）</li>
</ul></div>
</div></section>
<section><div class="wrap">
<h2><span class="en">MEDIA</span>メディア掲載</h2>
<ul class="media"><li><time>2026.8.24</time><div><span class="src">秋田魁新報（電子版）</span><a href="https://www.sakigake.jp/news/article/20260824AK0006/" rel="noopener">金沢・老舗酒蔵の歴史、3人芝居で描く　由利本荘出身の俳優・真坂雅さん出演</a><span class="tg">宵待ちの客</span></div></li><li><time>2026.4.5</time><div><span class="src">秋田魁新報（電子版）</span><a href="https://www.sakigake.jp/news/article/20260405AK0025/" rel="noopener">TDKの創業者・齋藤憲三の半生、朗読劇に　にかほ市で公演、俳優・真坂雅さんら出演</a><span class="tg">齋藤憲三</span></div></li><li><time>2026.4.4</time><div><span class="src">読売新聞（秋田版）</span><a href="https://www.yomiuri.co.jp/local/akita/news/20260404-GYTNT00378/" rel="noopener">TDK創業 斎藤憲三知って　出身のにかほで朗読劇</a><span class="tg">齋藤憲三</span></div></li><li><time>2026.3.22</time><div><span class="src">秋田魁新報（紙面・総合面）</span>斎藤憲三（TDK創業者）半生を朗読劇に　都内で29日上演、にかほ来月4日<span class="tg">齋藤憲三</span></div></li><li><time>2026.3.16</time><div><span class="src">秋田魁新報（電子版）</span><a href="https://www.sakigake.jp/news/article/20260316AK0011/" rel="noopener">由利本荘市で絵本朗読イベント、5作品披露　市出身の俳優・真坂雅さんが企画</a><span class="tg">ゆりほんじょう絵本シアター</span></div></li><li><time>2025.8</time><div><span class="src">読売新聞（紙面）</span>由利本荘市民劇団を立ち上げる会の活動<span class="tg">市民劇団</span></div></li><li><time>2024.8.4</time><div><span class="src">ステージナタリー</span><a href="https://natalie.mu/stage/news/585098" rel="noopener">秋田出身の生駒里奈、OKAMI企画との「辰子姫 弐」幕開けに「今回はどんな出会いがあるのか」</a><span class="tg">辰子姫 弐</span></div></li><li><time>2024.5.27</time><div><span class="src">日刊webあきたタウン情報</span><a href="https://web.akita-townjoho.jp/25cities/kenou/yurihonjo/20240527-akitaroudokuotogishibai/" rel="noopener">OKAMI企画×生駒里奈 秋田で育てる演劇プロジェクト「あきた朗読おとぎ芝居」インタビュー</a><span class="tg">あきた朗読おとぎ芝居</span></div></li><li><time>2024.5.15</time><div><span class="src">広報ゆりほんじょう（市長コラム）</span><a href="https://www.city.yurihonjo.lg.jp/1001506/1001553/1001598/1007671/1010090.html" rel="noopener">視点と始点 第12回「言葉の力」</a><span class="tg">あきた朗読おとぎ芝居</span></div></li></ul>
<h3 style="margin-top:32px;font-size:18px">主催者・施設による紹介</h3>
<ul class="media"><li><time>2026.10</time><div><span class="src">第一学院高等学校 秋田キャンパス</span><a href="https://www.daiichigakuin.ed.jp/campus/akita/blog/84701/" rel="noopener">【夢授業】演劇の世界に触れてみよう♪</a></div></li><li><time>2026.9</time><div><span class="src">由利本荘市（こどもプラザあおぞら）</span><a href="https://www.city.yurihonjo.lg.jp/1000003/1007703/1007691/1013853.html" rel="noopener">こどもプラザ あおぞら 9月イベント</a></div></li><li><time>2026.7</time><div><span class="src">あきた若者サポートステーション</span><a href="https://saposuteakita.com/news/20260727/5749/" rel="noopener">特別企画 コミュニケーションワークショップのお知らせ</a></div></li><li><time>2025.9</time><div><span class="src">由利本荘市立鶴舞小学校</span><a href="https://edu2.city.yurihonjo.lg.jp/tsurumai-es/school-life/school-life-8999/" rel="noopener">鶴舞小学校✕真坂雅さん④４～６年生</a></div></li><li><time>2025.7</time><div><span class="src">由利本荘市立鶴舞小学校</span><a href="https://edu2.city.yurihonjo.lg.jp/tsurumai-es/school-life/school-life-8715/" rel="noopener">鶴舞小学校✕真坂雅さん③</a></div></li><li><time>2025.6</time><div><span class="src">由利本荘市立鶴舞小学校</span><a href="https://edu2.city.yurihonjo.lg.jp/tsurumai-es/school-life/school-life-8268/" rel="noopener">鶴舞小×真坂雅さん</a></div></li><li><time>2025.1</time><div><span class="src">SHAKOBA（東京・竹芝）</span><a href="https://shakoba.com/all/3556/" rel="noopener">『TSUGUBAで語り継ぐ 朗読劇 白瀬矗』東京試演会</a></div></li></ul>
</div></section>
<section><div class="wrap list">
<h2><span class="en">ACTIVITIES</span>主要な活動・制作実績</h2>
<ul>
<li>秋田3都市巡回ワークショップ「声とからだであそぶ3日間」企画・製作（2026年）</li>
<li>TDK株式会社主催 朗読劇『齋藤憲三 ～たとえ どんなに 困難でも～』上演（2026年、東京・中野／秋田・にかほ）</li>
<li>ノアノオモチャバコとの共同企画 三人芝居『宵待ちの客』企画・出演（2026年、東京・中野／金沢）</li>
<li>あきた若者サポートステーション 特別企画「コミュニケーションワークショップ」講師（2026年8月）</li>
<li>第一学院高等学校 秋田キャンパス「夢授業」演劇ワークショップ講師（2026年10月）</li>
<li>こどもプラザあおぞら「おやこであそぼう！演じる絵本タイム」講師（2026年）</li>
<li>『ゆりほんじょう絵本シアター』（2026年、齋彌酒造店）</li>
<li>演劇カンパニー ノアノオモチャバコ（所属）あきた芸術劇場ミルハス 小ホール公演 出演</li>
<li>由利本荘市立鶴舞小学校 演劇・読み聞かせ授業（2025年6〜9月・全4回、1〜6年生）</li>
<li>「ヨコハマ学生演劇フェス」主催（2021年・2022年、スタジオHIKARI）</li>
<li>第60回西目中学校少年式 演劇公演 企画・製作・出演</li>
<li>TDK株式会社共催 地域振興事業『TSUGUBAで語り継ぐ 朗読劇 白瀬矗』企画・製作・出演（2025年、東京・竹芝／にかほ／由利本荘）</li>
<li>秋田で育てる演劇プロジェクト　生駒里奈氏出演作 企画・製作</li>
</ul>
<h3 style="margin-top:36px">教育・地域貢献活動（読み聞かせ・演劇指導）</h3>
<ul class="tags"><li>第一学院高等学校 秋田キャンパス</li><li>こどもプラザあおぞら</li><li>鶴舞小学校</li><li>西目中学校</li><li>本荘保育園</li><li>若草幼稚園</li><li>本荘中央こども園</li><li>鳥海保育園</li><li>岩城図書館</li><li>由利本荘市教育委員会（学校ワークショップ）</li><li>にかほ市教育委員会（朗読劇監修）</li></ul>
'''+ACT+'''
<h4 class="sub-h">こどもプラザあおぞら「おやこであそぼう！演じる絵本タイム」（2026年9月）</h4>
'''+gallery(['a02','a03','a04','a01'],'こどもプラザあおぞらでの親子向け読み聞かせ')+'''
<h3 style="margin-top:36px">過去の協賛・協力企業・団体（順不同）</h3>
<ul class="tags"><li>鳥海山 木のおもちゃ館</li><li>株式会社たけや製パン</li><li>YURIホールディングス株式会社</li><li>株式会社タカヤナギ</li><li>佐藤建設工業株式会社</li><li>三共施設株式会社</li><li>スダキ商事株式会社</li><li>スナックキュート</li><li>居酒屋えいちゃん</li><li>雪の茅舎クラブ</li><li>Coffee &amp; Gallery zawazawa</li><li>Hallo Mellow Yellow</li><li>アクアパル</li><li>由利本荘市文化交流館カダーレ</li></ul>
</div></section>
<section><div class="wrap">
<h2><span class="en">PRODUCTIONS</span>これまでの公演</h2>
<nav class="toc" aria-label="公演一覧">'''+toc+'''</nav>
'''+''.join(PRODS)+'''
</div></section>
'''
page('works/','実績・取引先｜OKAMI企画','OKAMI企画の公的助成の採択実績、学校・企業・自治体との活動実績、これまでの公演をご紹介します。',works,extra_head=LB_HEAD)

# ---------- CONTACT ----------
def ml(subj):
    return 'mailto:'+MAIL+'?subject='+urllib.parse.quote(subj)
types=[('学校・園のワークショップ／読み聞かせの依頼','学校・保育園・図書館など'),('企業・自治体との朗読劇・研修の相談','企画・研修・監修など'),('公演・市民向けワークショップについて','公演の内容・参加方法など'),('その他','取材・その他のご相談')]
kh='mailto:'+MAIL+'?subject='+urllib.parse.quote('【季報登録希望】')+'&body='+urllib.parse.quote('OKAMI企画季報の受け取りを希望します。\n\nお名前：\n（任意）真坂を知ったきっかけ：\n')
cards=''.join(f'<a href="{ml("【お問い合わせ】"+t)}">{t}<span>{s}</span></a>' for t,s in types)
contact=f'''<div class="page-h"><div class="wrap"><p class="eyebrow">CONTACT</p><h1>お問い合わせ</h1></div></div>
<section><div class="wrap">
<div class="lead"><p>ワークショップや公演のご依頼、朗読劇・研修のご相談など、お気軽にお問い合わせください。<br>「まずは話を聞いてみたい」という段階でも大歓迎です。</p></div>
<h2 style="margin-top:32px;font-size:20px">お問い合わせの種類を選んでください</h2>
<p style="font-size:14px;color:var(--mute);margin-top:-16px">選ぶと、件名が入った状態でメールソフトが開きます。</p>
<div class="types">{cards}</div>
<p>メールソフトが開かない場合は、下のアドレスに直接お送りください。</p>
<p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p>
<p style="font-size:14px;color:var(--ink-2)">お名前・ご所属・ご希望の日程・人数・ご予算などを書いていただけると、ご返信がスムーズです。</p>
<p style="font-size:14px;color:var(--ink-2)">料金の目安は60分 1万円〜（税込・交通費別途）です。ご予算に応じてご相談ください。（<a href="../service/#flow">ご依頼の流れ</a>）</p>
</div></section>
<section class="kihou" id="kihou"><div class="wrap">
<h2><span class="en">NEWSLETTER</span>メールのお便り「OKAMI企画季報」</h2>
<p>公演やワークショップのお知らせと、真坂の近況をメールでお届けしています（年に4回ほど・無料）。</p>
<p style="margin-top:22px"><a class="btn" href="{kh}">季報を受け取る（メールで登録）</a></p>
<p class="note-s">押すと、件名と本文の入ったメールが開きます。お名前を書いてそのまま送信してください。登録の完了は返信でお知らせします。配信停止も、いつでも同じアドレスへのメール1通で受け付けます。いただいたアドレスは季報の配信以外には使いません。</p>
</div></section>
'''
page('contents/','聴く・読む・観る｜OKAMI企画','真坂雅のポッドキャスト「よそみラジオ」、note、YouTubeから、演劇・教育・地域の話を選んで紹介します。','<div class="page-h"><div class="wrap"><p class="eyebrow">CONTENTS</p><h1>聴く・読む・観る</h1></div></div>\n<section><div class="wrap">\n<p class="sub-lead">演劇・教育・地域のことを中心に、真坂雅が発信しているコンテンツです。ポッドキャストには雑談の回もあります。</p>\n<h2><span class="en">LISTEN</span>聴く\u3000ポッドキャスト「真坂雅のよそみラジオ」</h2>\n<div class="sp-embed" id="spx"><button type="button" class="btn" onclick="var d=document.getElementById(\'spx\');d.innerHTML=\'&lt;iframe src=&quot;https://open.spotify.com/embed/show/6Y01lRiqQy7P388id684Ou&quot; width=&quot;100%&quot; height=&quot;352&quot; style=&quot;border:0;border-radius:12px&quot; allow=&quot;encrypted-media&quot; loading=&quot;lazy&quot; title=&quot;真坂雅のよそみラジオ&quot;&gt;&lt;/iframe&gt;\'">▶ ここで再生する（Spotify）</button>\n<p class="note-s">押すとSpotifyのプレーヤーを読み込みます。<a href="https://open.spotify.com/show/6Y01lRiqQy7P388id684Ou" rel="noopener">Spotifyで開く</a></p></div>\n<div class="cards"><a class="card" href="https://www.youtube.com/watch?v=sWQrahlz0bo" rel="noopener"><img src="../img/c-yt-sWQrahlz0bo.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">聴く</span><h3>よそみラジオ 第10回「教えるというより、一緒にやってみる。」</h3><p>絵本交換会、高校の夢授業、0〜3歳の親子との演劇体験。まったく違う3つの現場に共通していたこと。</p></div></a></div>\n<h2 style="margin-top:56px"><span class="en">READ</span>読む\u3000note</h2>\n<div class="cards"><a class="card" href="https://note.com/masaka38/n/nea07fcedd687" rel="noopener"><img src="../img/c-note-nea07fcedd687.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">読む</span><h3>母校の小学校で、演劇をやった。半年間、ぜんぶ本気で。</h3><p>移転が決まった母校・鶴舞小学校で、全学年と過ごした半年間の記録。</p></div></a><a class="card" href="https://note.com/masaka38/n/n6244a2a33ee5" rel="noopener"><img src="../img/c-note-n6244a2a33ee5.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">読む</span><h3>第60回の少年式で、『月、ミチル』を演じた日のこと。</h3><p>西目中学校の少年式で上演し、中学生からの質問に答えた日の話。</p></div></a><a class="card" href="https://note.com/masaka38/n/nb176177bee5c" rel="noopener"><img src="../img/c-note-nb176177bee5c.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">読む</span><h3>「劇団」をゼロから作りはじめてみた1年間。やってみてわかったこと。</h3><p>由利本荘市民劇団を立ち上げる会の、はじめの1年。</p></div></a></div>\n<p style="margin-top:14px"><a class="more-link" href="https://note.com/masaka38" rel="noopener">noteの記事一覧へ →</a></p>\n<h2 style="margin-top:56px"><span class="en">WATCH</span>観る\u3000YouTube</h2>\n<div class="cards"><a class="card" href="https://www.youtube.com/watch?v=OmAODeZczSk" rel="noopener"><img src="../img/c-yt-OmAODeZczSk.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">観る</span><h3>目の前の反応を見ながら進めていく時間について。</h3><p>0〜3歳の子どもたちと保護者の方との、絵本を使った演劇体験の話。</p></div></a><a class="card" href="https://www.youtube.com/watch?v=89UrGhq8Gog" rel="noopener"><img src="../img/c-yt-89UrGhq8Gog.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">観る</span><h3>年末、秋田で「演じる側」になってみませんか？</h3><p>歌う。踊る。演じてみる。年齢も経験も問わない参加型ワークショップのご案内。</p></div></a><a class="card" href="https://www.youtube.com/watch?v=_ZIPtnv5JOQ" rel="noopener"><img src="../img/c-yt-_ZIPtnv5JOQ.webp" width="640" height="360" alt="" loading="lazy"><div class="b"><span class="tag">観る</span><h3>舞台『宵待ちの客』紹介映像</h3><p>金沢の酒蔵を舞台にした三人芝居。金沢ナイトミュージアム2026の見本市用映像。</p></div></a></div>\n<p style="margin-top:14px"><a class="more-link" href="https://www.youtube.com/@theokamiproject8484" rel="noopener">YouTubeチャンネルへ →</a></p>\n</div></section>\n<!--LATEST--><section><div class="wrap" style="text-align:center">\n<h2 style="margin-bottom:14px">一緒に、やってみませんか</h2>\n<p>ワークショップや読み聞かせ、朗読劇のご相談はお気軽にどうぞ。</p>\n<p style="margin-top:22px"><a class="btn" href="../service/">できることを見る</a>\u3000<a class="btn" href="../contact/">お問い合わせ</a></p>\n</div></section>\n'.replace('<!--LATEST-->',latest_html()))
page('contact/','お問い合わせ｜OKAMI企画','演劇ワークショップ・読み聞かせのご依頼、朗読劇・研修のご相談はこちらから。OKAMI企画（秋田県由利本荘市）',contact)

# ---------- extras ----------
shutil.copy(os.path.join(B,'style.css'),os.path.join(R,'style.css'))
shutil.copy(os.path.join(B,'lightbox.js'),os.path.join(R,'lightbox.js'))
open(os.path.join(R,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
urls=''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{__import__('datetime').date.today().isoformat()}</lastmod></url>' for p,_ in NAV)
open(os.path.join(R,'sitemap.xml'),'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
open(os.path.join(R,'.nojekyll'),'w').write('')
print('built', 'mail=placeholder' if MAIL=='__SITE_MAIL__' else 'mail=set')

# ---- 仕上げ：画像に幅・高さと srcset を付ける／404ページ ----
SIZES={'jg':'(max-width:760px) 45vw, 300px','fl':'(max-width:760px) 90vw, 460px','def':'(max-width:760px) 90vw, 460px'}
def fix(html):
    def rp(m):
        tag=m.group(0);pre,name=m.group(1),m.group(2)
        if name not in META: return tag
        tw,th=META[name]['t'];sw,sh=META[name]['s']
        tag=tag.replace(f'src="{pre}img/{name}-s.webp"',f'src="{pre}img/{name}-s.webp" srcset="{pre}img/{name}-t.webp {tw}w, {pre}img/{name}-s.webp {sw}w" sizes="__SZ__"')
        if 'width=' not in tag: tag=tag.replace('<img ',f'<img width="{sw}" height="{sh}" ')
        return tag
    html=re.sub(r'<img [^>]*src="((?:\.\./)?)img/([a-z0-9-]+)-s\.webp"[^>]*>',rp,html)
    html=re.sub(r'(<a class="ph"[^>]*>)(<img[^>]*?)__SZ__',lambda m:m.group(1)+m.group(2)+SIZES['jg'],html)
    return html.replace('__SZ__',SIZES['def'])
for path,_ in NAV:
    f=os.path.join(R,path,'index.html');t=fix(open(f).read());open(f,'w').write(t)
nf='<div class="page-h"><div class="wrap"><p class="eyebrow">404</p><h1>ページが見つかりません</h1></div></div><section><div class="wrap"><p>お探しのページは移動したか、削除された可能性があります。</p><p><a class="btn" href="/">トップページへ</a></p></div></section>'
page('404/','ページが見つかりません｜OKAMI企画','OKAMI企画',nf)
html=open(os.path.join(R,'404','index.html')).read().replace('href="../','href="/').replace('src="../','src="/')
html=html.replace('<meta name="description"','<meta name="robots" content="noindex">\n<meta name="description"')
open(os.path.join(R,'404.html'),'w').write(html);shutil.rmtree(os.path.join(R,'404'))
print('finished')
import subprocess;subprocess.run([sys.executable if 'sys' in dir() else 'python3',os.path.join(B,'post.py')],check=True)

#!/usr/bin/env python3
"""Dance zone VIVACE 中間バージョン — 静的HTMLの生成スクリプト。
事実（料金・時間・先生・FAQ・アクセス）は dance-zone-vivace-mature（スタイルC）から転記。
"""
from PIL import Image
import os

LINE = "https://line.me/R/ti/p/@dancezonevivace"
TEL = "tel:08043920798"
IG = "https://www.instagram.com/vivacedancezone/"
MAP = "https://www.google.com/maps/search/?api=1&query=%E5%85%B5%E5%BA%AB%E7%9C%8C%E6%98%8E%E7%9F%B3%E5%B8%82%E5%A4%A7%E4%B9%85%E4%BF%9D%E7%94%BA%E9%A7%85%E5%89%8D1%E4%B8%81%E7%9B%AE11-8"
NAV = [("index", "ホーム"), ("lesson", "レッスンと料金"), ("schedule", "スケジュール"), ("events", "イベント"),
       ("faq", "ご質問"), ("access", "アクセス"), ("trial", "体験の流れ")]


def K(*ph):
    """文節ごとに改行しない塊にする（文節で折り返す）"""
    return "".join(f'<span class="k">{p}</span>' for p in ph)


def img(src, alt, cls="", lazy=True):
    w, h = (640, 440) if src.endswith(".svg") else Image.open(os.path.join(os.path.dirname(__file__) or ".", src)).size
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy"' if lazy else ""
    return f'<img{c} src="./{src}" width="{w}" height="{h}" alt="{alt}"{l}>'


def petals(items):
    return "".join(f'<i class="{c}" style="--x:{x}%;--d:{d}s;--s:{s}rem"></i>' for x, d, s, c in items)


PET = petals([(6, 0, 1.1, "pt"), (20, 5, .9, "lf"), (36, 9, 1.2, "pt"), (54, 2.5, 1, "lf"), (70, 7, 1.1, "pt"), (90, 4, .9, "lf")])


def page(key, title, desc, body):
    nav = "".join(f'<a href="./{k}.html"{" aria-current=page" if k == key else ""}>{t}</a>' for k, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}｜Dance zone VIVACE</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#23262a">
<link rel="icon" href="./assets/images/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@400;500;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="./css/mid.css">
</head>
<body>
<header class="hd"><div class="hd-in">
<a class="brand" href="./index.html" aria-label="Dance zone VIVACE トップ"><img src="./assets/images/vivace-mark-black.png" width="46" height="40" alt=""><span>VIVACE</span></a>
<nav class="gnav" aria-label="メインメニュー">{nav}</nav>
<details class="menu"><summary>メニュー</summary><nav aria-label="スマホ用メニュー">{nav}</nav></details>
</div></header>
<main>
{body}
</main>
<footer class="ft">
<img class="ft-logo" src="./assets/images/vivace-mark-white.png" width="84" height="74" alt="">
<p class="ft-name">Dance zone VIVACE</p>
<p>〒674-0058 兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</p>
<p>JR神戸線 大久保駅 徒歩2分</p>
<p>10:00〜21:00 ／ 定休日：日曜日 ／ <a href="{TEL}">080-4392-0798</a></p>
<p>LINE <a href="{LINE}" target="_blank" rel="noopener">@dancezonevivace</a></p>
<p class="igrow"><a class="ig" href="{IG}" target="_blank" rel="noopener">Instagram @vivacedancezone</a></p>
<p class="small">© Dance zone VIVACE ／ Studio AKASHI による中間バージョンの試作です</p>
</footer>
<div class="fix" aria-label="かんたん連絡">
<a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで体験予約</a>
<a class="btn ghost" href="./trial.html">体験の流れ</a>
<a class="btn ghost" href="{TEL}">電話</a>
</div>
</body>
</html>
"""


def hero(en, h1, lead=""):
    p = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<section class="phero"><div class="notes" aria-hidden="true">{PET}</div>'
            f'<span class="en">{en}</span><h1>{h1}</h1>{p}</section>')


def h2(t, sub=""):
    s = f'<p class="sub">{sub}</p>' if sub else ""
    return f'<div class="sh"><i class="orn" aria-hidden="true"></i><h2>{t}</h2>{s}</div>'


def fig(src, alt, label, cls="", tone="", lazy=True):
    return (f'<figure class="{cls}">{img(src, alt, "ph " + ("arch" if "arch" in cls else ""), lazy)}'
            f'<figcaption class="dot {tone}">{label}</figcaption></figure>')


pages = {}

# ------------------------------------------------------------------ HOME
reasons = [
    ("01", "はじめてでも、お一人でも", "通われている方のほとんどが、お一人でのスタートです。一人ひとりのペースに合わせて、基礎から丁寧に。"),
    ("02", "関西トップクラスの現役プロ", "関西チャンピオン6年連続・全日本ファイナリストの三上哲史とジャスミヤが、直接レッスンします。"),
    ("03", "駅から徒歩2分の明るい空間", "自然光が入る開放的なフロアに、グレーの壁と植物。お買い物やお仕事帰りにも通いやすい場所です。"),
    ("04", "仲間と笑い合える", "和やかなグループレッスンに加えて、不定期でホームパーティーや発表会も開いています。"),
]
rs = "".join(f'<li><b>{n}</b><h3>{t}</h3><p>{d}</p></li>' for n, t, d in reasons)

pages["index"] = page("index", "明石・大久保の社交ダンス教室", "明石・JR大久保駅徒歩2分の社交ダンス教室。40分無料体験、入会金・月会費なし。", f"""
<section class="top"><div class="notes" aria-hidden="true">{PET}</div>
<div class="top-in">
<div class="top-txt">
<img class="logo" src="./assets/images/vivace-logo-black.png" width="900" height="1122" alt="Dance zone VIVACE ロゴ">
<p class="en">AKASHI OKUBO — BALLROOM DANCE STUDIO</p>
<h1>{K("心踊る、", "まいにちを。")}</h1>
<p class="lead">{K("音楽に身をまかせて、", "自然と笑顔がこぼれる", "ひととき。")}</p>
<p class="chips"><span>40分 無料体験</span><span class="g">入会金・月会費なし</span></p>
<p class="cta-row"><a class="btn line" href="./trial.html">体験レッスンの流れ</a><a class="btn ghost" href="{LINE}" target="_blank" rel="noopener">LINEで相談</a></p>
</div>
<div class="top-art">
<div class="arch-wrap">{img("assets/images/hero-hold.jpg", "手を取り合って踊る講師ペア", "ph arch", False)}</div>
<img class="flw f1" src="./assets/images/flowers/wreath-cutout.png" width="900" height="900" alt="冬の花のリース">
<span class="dot big">40分<br>無料<br>体験</span>
</div>
</div>
</section>

<section class="sec"><div class="wrap">
{h2("VIVACEのいいところ", "「VIVACE」は音楽用語で「活き活きと」という意味です")}
<ul class="reasons">{rs}</ul>
<ul class="nums">
<li><b>40<small>分</small></b><span>無料マンツーマン体験</span></li>
<li><b>0<small>円</small></b><span>入会金・月会費</span></li>
<li><b>2<small>分</small></b><span>JR大久保駅 徒歩</span></li>
</ul>
</div></section>

<section class="sec mist"><div class="wrap">
{h2("スタジオの雰囲気")}
<div class="photos collage">
{fig("assets/images/real-dance-studio.jpg", "明るいスタジオで踊る様子", K("明るい", "スタジオ"), "", "")}
{fig("assets/images/real-group-smile.jpg", "グループで笑うレッスン風景", K("みんなで", "笑顔"), "arch", "red")}
{fig("assets/images/reason-beginner.jpg", "初めての方と講師が手を取り合う様子", K("はじめてでも", "安心"), "", "green")}
</div>
<div class="flw-row" aria-hidden="true"><img class="flw f2" src="./assets/images/flowers/flower-gallery.png" width="720" height="686" alt=""></div>
</div></section>

<section class="sec"><div class="wrap">
{h2("料金の目安", "くわしくはレッスンのページで")}
<ul class="prices">
<li class="free"><span>体験</span><b>40分 無料</b></li>
<li><span>入門コース</span><b>2,250円<small>／25分</small></b></li>
<li><span>初心者コース</span><b>2,700円<small>／25分</small></b></li>
<li><span>個人レッスン</span><b>4,200円〜<small>／25分</small></b></li>
<li><span>グループ</span><b>1,500円〜<small>／1回</small></b></li>
</ul>
<p class="tag g">入会金・月会費は無料です</p>
<p class="more"><a href="./lesson.html">レッスンと料金を見る →</a></p>
</div></section>

<section class="sec mist"><div class="wrap">
{h2("お客様の声", "Google口コミより")}
<div class="voices">
<blockquote><p>{K("感動♥&nbsp;", "スタジオも綺麗で、", "駅近だから", "通いやすいと思います！")}</p><cite>Setsuko　★5</cite></blockquote>
<blockquote><p>{K("若くてオシャレな", "先生お二人が、", "気さくで優しい", "空気の空間を", "感じさせてくださいます。")}</p><cite>優子　★5</cite></blockquote>
<blockquote><p>{K("先生方も", "とても親切で、", "初めての私でも", "楽しくダンスの練習が", "できました！")}</p><cite>りか　★5（抜粋）</cite></blockquote>
</div>
</div></section>

<section class="sec"><div class="wrap">
{h2("先生")}
<div class="photos two-p">
{fig("assets/images/instructor-mikami.jpg", "三上哲史先生", "三上 哲史", "arch", "")}
{fig("assets/images/instructor-jasmiya.jpg", "ジャスミヤ先生", "ジャスミヤ", "arch", "red")}
</div>
<p class="center">{K("お二人とも、", "関西アマチュアチャンピオンの", "JBDF公認講師です。")}</p>
<p class="more"><a href="./lesson.html#teachers">先生の紹介を読む →</a></p>
</div></section>

<section class="sec mist"><div class="wrap two">
<div class="evcard">
{img("assets/images/event-valentine.jpg", "スイートヴァレンタインパーティーの様子", "ph")}
</div>
<div>
{h2("イベント")}
<p class="badge">受付中</p>
<p class="big">VIVACE SWEET VALENTINE PARTY</p>
<p>2027年2月14日(日) 12:00〜</p>
<p class="more"><a href="./events.html">イベント情報を見る →</a></p>
</div>
</div></section>

<section class="sec"><div class="wrap two rev">
<figure class="tilt">{img("assets/images/access-entrance.jpg", "スタジオの入口", "ph arch")}<figcaption class="dot green">{K("ここが", "入口")}</figcaption></figure>
<div>
{h2("場所・アクセス")}
<p class="big">JR大久保駅 徒歩2分</p>
<p>〒674-0058<br>兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</p>
<p>10:00〜21:00 ／ 定休日：日曜日</p>
<p class="more"><a href="./access.html">道順を見る →</a></p>
</div>
</div></section>

<section class="cta"><div class="notes" aria-hidden="true">{PET}</div><div class="wrap">
<h2>{K("まずは40分、", "無料で", "踊ってみませんか。")}</h2>
<p>{K("「まずは見学だけ」", "「少し相談してみたい」という方も、", "公式LINEからどうぞ。")}</p>
<p class="cta-row"><a class="btn light" href="{LINE}" target="_blank" rel="noopener">LINEで体験予約</a><a class="btn outline" href="./trial.html">体験の流れ</a></p>
</div></section>
""")

# ------------------------------------------------------------------ LESSON
pages["lesson"] = page("lesson", "レッスンと料金", "Dance zone VIVACEのレッスンと料金。40分無料体験、入会金・月会費なし。", hero("LESSONS & PRICING", "レッスンと料金", K("わかりやすく、", "続けやすい料金です。")) + f"""
<section class="sec"><div class="wrap">
<p class="tag g">入会金・月会費は無料です</p>
<div class="cards">
<article class="card free"><span class="lb">はじめての方に</span><h3>マンツーマン体験レッスン</h3><p class="pr">40分 無料</p>
<p>{K("簡単なパーティーダンス", "（ブルース・ジルバ）に", "楽しく挑戦できます。")}</p><p>動きやすい普段着でお越しください。室内履き・スカートの無料レンタルもあります。</p></article>
<article class="card"><span class="lb">はじめての方に</span><h3>入門コース</h3><p class="pr">2,250円<small>／25分・1回あたり</small></p>
<p>ブルース・ジルバ・マンボなど、はじめての方にやさしい種目からスタート。</p><p class="note">4回分チケット制（お好きな日時で受講可能）</p></article>
<article class="card"><span class="lb">基本の種目に挑戦</span><h3>初心者コース</h3><p class="pr">2,700円<small>／25分・1回あたり</small></p>
<p>ワルツ・タンゴ・チャチャチャ・ルンバなど、憧れの社交ダンス種目にチャレンジ。</p><p class="note">8回分カード制（お好きな日時で受講可能）</p></article>
<article class="card"><span class="lb">1対1でじっくり上達</span><h3>個人レッスン</h3><p class="pr">4,200円〜<small>／25分</small></p>
<p>ご自身のペースや目標に合わせて、オーダーメイドで指導します。</p><p class="note">ジャスミヤ 4,200円〜／三上哲史 4,500円〜（25分・40分・55分／都度払い可）</p></article>
<article class="card"><span class="lb">仲間と楽しく踊る</span><h3>グループレッスン</h3><p class="pr">1,500円〜<small>／1回</small></p>
<p>音楽に合わせて仲間と和やかに学べるクラス。個人レッスンとの併用もできます。</p></article>
</div>
<p class="center">お支払いは現金での都度払いが基本です（入門・初心者コース等はチケット制）。<br>どのコースが合うかは、体験レッスンのときにご提案します。</p>
</div></section>

<section class="sec mist"><div class="wrap">
{h2("ご新規様割", "経験者で、当スタジオが初めての方")}
<div class="cards two-c">
<article class="card"><h3>個人レッスン</h3><p class="pr">30%オフ</p></article>
<article class="card"><h3>グループクラス</h3><p class="pr">40%オフ</p></article>
</div>
<p class="center note">※ご新規様割をご利用の場合は、チケットをご購入いただきます。</p>
</div></section>

<section class="sec" id="teachers"><div class="wrap">
{h2("先生紹介", "国内外で磨いた確かな技術と、親しみやすい人柄で")}
<div class="teachers">
<article class="teacher">
{img("assets/images/instructor-mikami.jpg", "三上哲史先生", "ph arch")}
<div><p class="role">代表 ／ JBDF公認講師</p><h3>三上 哲史 <small>Satoshi Mikami</small></h3>
<p class="badge">関西アマチュアチャンピオン 6年連続</p>
<p>JBDF全日本アマチュア選手権ファイナリスト／JBDF西部全関西プロファイナリスト</p>
<p>18歳より社交ダンスを始め、ジャスミヤとパートナーシップを組み関西チャンピオン・全日本ファイナリストとして実績を重ねる。ターンプロ後はJBDF関西プロファイナリストとして活躍中。イギリス・アメリカ・ドイツ・デンマークなど海外留学で磨いた技術と感性を活かし、情熱的で丁寧な指導を行っています。</p>
<p class="note">出身地：西宮市（誕生日：2月22日）／趣味：愛犬・植物のお世話・お酒・コーヒー・ダンスの勉強</p>
<p class="say">「見た目はクール？と言われますが、実は結構おしゃべりです。社交ダンスは技術も大切ですが、楽しむことも上達の近道だと思います。初心者の方から上級者の方もまずは気軽に、一緒に楽しく上達していきましょう。」</p></div>
</article>
<article class="teacher">
{img("assets/images/instructor-jasmiya.jpg", "ジャスミヤ先生", "ph arch")}
<div><p class="role">講師 ／ JBDF公認講師</p><h3>ジャスミヤ <small>Jasmiya</small></h3>
<p class="badge">関西アマチュアチャンピオン</p>
<p>JBDF全日本アマチュア選手権ファイナリスト／JBDF西部全関西プロファイナリスト</p>
<p>9歳より社交ダンスを始め、競技会へ出場。その後、三上哲史とパートナーシップを組み数々のタイトルを獲得し、現在はJBDF関西プロファイナリストとして活躍中。イギリス・アメリカ・中国・マレーシア・デンマークなど海外留学の経験を活かし、一人ひとりに寄り添ったきめ細やかな指導を行っています。</p>
<p class="note">出身地：神戸市（誕生日：12月31日）／趣味：写真・お料理・メイクアップ・手芸</p>
<p class="say">「『できた！』とひとつずつの成長を一緒に楽しみながらレッスンをしたいです。ダンスで笑顔に、そして毎日にもっと自信を持っていただけるように頑張ります。」</p></div>
</article>
</div>
<p class="more"><a href="./schedule.html">スケジュールを見る →</a>　<a href="./trial.html">体験の流れ →</a></p>
</div></section>
""")

# ------------------------------------------------------------------ SCHEDULE
def cls(time, name, meta):
    return f'<div class="cl-item"><p class="time">{time}</p><h4>{name}</h4><p>{meta}</p></div>'


pages["schedule"] = page("schedule", "スケジュール", "Dance zone VIVACEのグループクラス時間割。", hero("SCHEDULE", "スケジュール", K("曜日別の", "グループクラスの", "時間割です。")) + f"""
<section class="sec"><div class="wrap narrow">
<div class="day"><b>月<small>MON</small></b><div>{cls("17:30 – 18:30", "初級クラス", "種目：スタンダード・ラテン<br>1回 1,500円 ／ 講師：ジャスミヤ<br>対象：社交ダンスを始めて半年以上の方")}</div></div>
<div class="day"><b>水<small>WED</small></b><div>
{cls("11:50 – 13:10", "中級クラス", "種目：スタンダード・ラテン<br>1回 1,900円 ／ 講師：三上哲史 &amp; ジャスミヤ<br>対象：社交ダンスを始めて1年以上の方")}
{cls("17:30 – 18:20", "キッズクラス", "種目：スタンダード・ラテン<br>1回 1,500円 ／ 講師：ジャスミヤ<br>対象：6才〜12才")}
{cls("20:00 – 20:50", "ティーンクラス", "種目：スタンダード・ラテン<br>1回 1,500円 ／ 講師：三上哲史<br>対象：13才〜18才")}</div></div>
<div class="day"><b>土<small>SAT</small></b><div>
{cls("12:00 – 12:55", "LATIN STARS", "種目：ラテン（フォーメーション）<br>月謝制 1回あたり1,500円（単発 1,700円）<br>講師：ジャスミヤ ／ 対象：1年以上の方")}
{cls("14:00 – 15:20", "中級クラス", "種目：スタンダード・ラテン<br>1回 1,900円 ／ 講師：三上哲史 &amp; ジャスミヤ<br>対象：社交ダンスを始めて1年以上の方")}</div></div>
<div class="box">
<h3>個人レッスン・体験レッスンのご予約</h3>
<p>個人レッスンは 10:00〜21:00（月・火・水・木・金・土）で、お好きな日時を公式LINEからご予約いただけます。</p>
<p class="tag r">定休日：日曜日 ／ 年末年始休業：12月29日(火)〜1月3日(日)</p>
<p class="cta-row"><a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで空き状況を相談</a></p>
</div>
</div></section>
""")

# ------------------------------------------------------------------ EVENTS
def ev(photo, alt, state, name, kana, rows, desc, tone):
    r = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
    return (f'<article class="event"><div class="ev-ph">{img(photo, alt, "ph arch")}<span class="dot {tone}">{state}</span></div>'
            f'<div><h3>{name}</h3><p class="kana">{kana}</p><dl class="info">{r}</dl><p>{desc}</p></div></article>')


pages["events"] = page("events", "イベント情報", "Dance zone VIVACEのパーティー情報。", hero("EVENTS & PARTIES", "イベント情報", K("VIVACE会員様以外の方の", "ご参加も", "大歓迎です。")) + f"""
<section class="sec"><div class="wrap narrow">
{ev("assets/images/event-valentine.jpg", "スイートヴァレンタインパーティーの様子", "受付中", "VIVACE SWEET VALENTINE PARTY", "スイート ヴァレンタイン パーティー",
    [("日時", "2027年2月14日(日) 12:00〜"), ("料金", "11,000円（35名様限定）"), ("場所", "Dance zone VIVACE"), ("ドレスコード", "レッドカラー")],
    "バレンタインスイーツ＆軽食・フリードリンク付き。プロアテンダント6名（城山永輝先生・中川駿佐先生・大橋耕次郎先生・中田裕也先生・三上哲史先生・Jasmiya先生）＋アマチュア1名", "red")}
{ev("assets/images/event-disco.jpg", "ディスコナイトパーティーの様子", "受付終了", "VIVACE DISCO NIGHT PARTY", "ヴィヴァーチェ ディスコ ナイト パーティー",
    [("日時", "2026年11月15日(日) 16:30〜"), ("料金", "11,000円（25名様限定）"), ("場所", "Dance zone VIVACE")],
    "軽食・フリードリンク付き、プロアテンダント5名でお届けしたVIVACE初のナイトパーティー。70〜80年代の音楽とミラーボールの下でダンスタイム・抽選ミックスを開催しました。", "gray")}
{ev("assets/images/event-pink.jpg", "サマーピンクパーティーの様子", "受付終了", "TROPICAL SUMMER PINK PARTY", "トロピカル サマー ピンク パーティー",
    [("日時", "2026年9月20日(日) 12:00〜"), ("料金", "11,000円"), ("場所", "Dance zone VIVACE")],
    "軽食・フリードリンク付き、プロアテンダント6名・アマチュア1名とピンクのドレスコードで盛り上がったサマーパーティーです。", "gray")}
<div class="box"><h3>パーティーのご予約は公式LINEから</h3><p>「参加します！」とメッセージをお送りください。</p>
<p class="cta-row"><a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで予約</a></p></div>
</div></section>
""")

# ------------------------------------------------------------------ FAQ
FAQ = [
    ("レッスンのこと", [
        ("ダンスがまったく初めてでも大丈夫ですか？", "はい、大丈夫です。初心者の方が安心して始められるよう、一人ひとりのペースに合わせて丁寧にレッスンを行っています。"),
        ("社交ダンスはペアで踊るものですが、一人でも習えますか？", "はい、もちろんです。個人レッスンでは講師と、グループクラスでは受講されている生徒様同士や講師と踊ります。皆様お一人でご参加される方がほとんどですのでご安心ください。"),
        ("社交ダンスは何歳から始められますか？年齢制限はありますか？", "年齢制限はありません。3歳から70代以上の方まで、キッズ〜シルバー世代の幅広い方に通っていただいています。ご不安な方はまずは無料体験レッスンからお試しください。"),
        ("講師は男性・女性を選べますか？", "はい、個人レッスンに限りお選びいただけます。お申込みの際にご希望をお知らせください。"),
        ("ダンスシューズは必要ですか？どんな服装で行けば良いですか？", "服装は動きやすい普段着でOKです（Tシャツやパンツ、ワンピースなど）。シューズも初めは室内履きで大丈夫ですし、無料のレンタルシューズ・スカートもございます。慣れてきたらご予算に合わせてスタジオからダンスシューズをご提案することも可能です。"),
        ("社交ダンス経験者ですが、体験レッスンはできますか？", "はい、可能です。経験者の方にもグループレッスン・個人レッスン（40分）を無料でお試しいただけますので、LINEやお電話にてお気軽にお申し付けください。"),
        ("グループレッスンと個人レッスン、どちらがおすすめですか？", "レベルやペース、ご予算に合わせて最適なプランをご提案させていただきます。まずはLINEやお電話にてお気軽にご相談ください。"),
    ]),
    ("料金・お支払いのこと", [
        ("入会金・月会費はかかりますか？", "いいえ、入会金・月会費は無料です。"),
        ("支払い方法は何がありますか？", "現金の都度払いとなります。お得な入門コース（4回分チケット）、初心者コース（8回分カード）、ご新規様割・キャンペーンをご利用の場合のみチケットをご購入いただいております。なお、ご購入いただいたチケットのご返金は致しかねますのでご了承ください。"),
        ("キャンセル料はありますか？", "個人レッスンのみ、前日キャンセルはレッスン代金の50%、当日キャンセルは100%を頂戴しております。日程変更をご希望の場合はお早めにご連絡ください。"),
    ]),
    ("スタジオのこと", [
        ("駐車場や更衣室はありますか？", "更衣室はスタジオ内にございますので、レッスンの前後にお気軽にご利用いただけます。恐れ入りますが提携駐車場はございませんので、お車でお越しの際は近隣のコインパーキングをご利用ください。"),
    ]),
]
fq = ""
for g, items in FAQ:
    fq += f'<h2 class="gh">{g}</h2>' + "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
pages["faq"] = page("faq", "よくあるご質問", "Dance zone VIVACEのよくあるご質問。", hero("FAQ", "よくあるご質問", K("はじめての方から", "よくいただく質問を", "まとめました。")) + f"""
<section class="sec"><div class="wrap narrow">{fq}
<p class="center">ほかに気になることは、<a href="{LINE}" target="_blank" rel="noopener">LINE</a>か<a href="{TEL}">お電話</a>でお気軽にどうぞ。</p>
</div></section>
""")

# ------------------------------------------------------------------ ACCESS
pages["access"] = page("access", "アクセス", "Dance zone VIVACEへのアクセス。JR大久保駅徒歩2分。", hero("ACCESS", "アクセス", K("JR神戸線「大久保駅」から", "徒歩2分です。")) + f"""
<section class="sec"><div class="wrap two rev">
<figure class="tilt">{img("assets/images/access-entrance.jpg", "スタジオの入口", "ph arch")}<figcaption class="dot green">{K("ここが", "入口")}</figcaption></figure>
<div>
<dl class="info">
<dt>スタジオ名</dt><dd>Dance zone VIVACE（ダンスゾーン ヴィヴァーチェ）</dd>
<dt>住所</dt><dd>〒674-0058<br>兵庫県明石市大久保町駅前1丁目11-8 水田ビル3F</dd>
<dt>最寄り駅</dt><dd>JR神戸線「大久保駅」徒歩2分</dd>
<dt>営業時間</dt><dd>10:00〜21:00</dd>
<dt>定休日</dt><dd>日曜日</dd>
<dt>電話</dt><dd><a href="{TEL}">080-4392-0798</a></dd>
<dt>LINE</dt><dd><a href="{LINE}" target="_blank" rel="noopener">@dancezonevivace</a></dd>
</dl>
<p><a class="btn dark" href="{MAP}" target="_blank" rel="noopener">地図アプリで開く</a></p>
</div></div></section>
<section class="sec mist"><div class="wrap narrow">
{h2("JR大久保駅からの道順", "徒歩2分")}
<ol class="route">
<li>JR神戸線「大久保駅」の改札を出て、右に曲がります。</li>
<li>右手側の階段を降り、左に曲がってローソンを通り過ぎ、横断歩道を渡ります。</li>
<li>まっすぐ直進し、十字路の左手にある「S＋（美容室）」を左に曲がります。</li>
<li>1階に「S＋（美容室）」のある水田ビルの3階がスタジオです。</li>
</ol>
<figure class="mapfig">{img("assets/svg/access-map.svg", "JR大久保駅からスタジオまでの道順イメージ（縮尺なし）", "ph map")}</figure>
<p class="center">1階エントランスの「Dance zone VIVACE」の立て看板が目印です。奥のエレベーターまたは階段で3階へどうぞ。</p>
<p class="center">更衣室はスタジオ内にあります。提携駐車場はないため、お車の方は近隣のコインパーキングをご利用ください。</p>
</div></section>
""".replace('width="640" height="440"', 'width="640" height="440"'))

# ------------------------------------------------------------------ TRIAL
pages["trial"] = page("trial", "体験レッスンの流れ", "40分無料の体験レッスンの流れ。", hero("TRIAL FLOW", "体験レッスンの流れ", K("かんたん3ステップ。", "特別な準備はいりません。")) + f"""
<section class="sec"><div class="wrap narrow">
<p class="chips c"><span>40分 無料</span><span class="g">入会金・月会費なし</span></p>
<ol class="steps">
<li><b>1</b><div><h3>公式LINEで体験レッスンを予約</h3><p>公式LINE（@dancezonevivace）をお友達登録のうえ、「お名前」と「ご希望の日時」をメッセージでお送りください。24時間以内にご返信いたします。</p></div></li>
<li><b>2</b><div><h3>ご来店。笑顔でお出迎えします</h3><p>JR大久保駅から徒歩2分、水田ビルの3階へ。カウンターで講師が笑顔でお出迎えします。更衣室もありますので、お着替えも安心です。</p></div></li>
<li><b>3</b><div><h3>40分体験レッスンのスタート</h3><p>ご自身のペースでゆっくり一歩ずつ。簡単なパーティーダンス（ブルース・ジルバ）を音楽に合わせて体験していただけます。終了後はご質問やご相談もお気軽にどうぞ。</p></div></li>
</ol>
<div class="cards two-c">
<article class="card"><span class="lb">服装</span><h3>動きやすい普段着でOK</h3><p>無料スカートレンタルあり</p></article>
<article class="card"><span class="lb">持ち物</span><h3>室内履き（手ぶらでも可）</h3><p>無料レンタルシューズあり</p></article>
</div>
<div class="photos two-p collage2">
{fig("assets/images/hero-joy.jpg", "楽しそうに踊る様子", K("たのしい", "40分"), "arch", "")}
{fig("assets/images/real-group-smile.jpg", "グループで笑うレッスン風景", K("みんなで", "笑顔"), "", "red")}
</div>
<p class="center cta-row"><a class="btn line" href="{LINE}" target="_blank" rel="noopener">LINEで体験予約</a><a class="btn dark" href="{TEL}">電話：080-4392-0798</a></p>
</div></section>
""")

for k, v in pages.items():
    with open(os.path.join(os.path.dirname(__file__) or ".", f"{k}.html"), "w", encoding="utf-8") as f:
        f.write(v)
print("ok", list(pages))

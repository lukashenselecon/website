# -*- coding: utf-8 -*-
import os, io, shutil, hashlib

def _v(path):
    """Short content hash, so a changed file is never served from cache."""
    try:
        return hashlib.md5(io.open(path, "rb").read()).hexdigest()[:8]
    except OSError:
        return "1"

CSS_V = _v("assets/style.css")
OFFICE_HOURS_JS_V = _v("assets/office-hours.js")
OFFICE_HOURS_CONFIRMED_JS_V = _v("assets/office-hours-confirmed.js")
from data import PUBS, WPS, WIP, NPR

SITE="https://lukashensel.com"
EMAIL="lukas.hensel@gsm.pku.edu.cn"

# --- things you may want to change -------------------------------------
# Office hours, shown on the home page and repeated on Teaching.
# For a fixed slot, write it out, e.g.
#   OFFICE_HOURS_EN = "Wednesdays 14:00–16:00, Guanghua Building 2, Room 217"
#   OFFICE_HOURS_ZH = "每周三 14:00–16:00，光华管理学院 2 号楼 217 室"
OFFICE_HOURS_EN = "Tuesdays 10:00–11:45, Guanghua Building 2, Office 343."
OFFICE_HOURS_ZH = "每周二 10:00–11:45（北京时间），光华管理学院 2 号楼 343 室。"
OFFICE_HOURS_HOME_HIDES = "2026-11-11"  # Beijing date, after today's office hours.
OFFICE_HOURS_HOME_RESUMES = "2026-11-25"  # Beijing date, after two travel Tuesdays.

# Profile links. Leave a value empty and the link is left off the page.
TWITTER = "LukasHenselEcon"
ORCID   = "0000-0002-4962-2885"
BLUESKY = "lukashenselecon.bsky.social"
LINKEDIN = "lukas-hensel-economics"   # the part after /in/
SCHOLAR = "https://scholar.google.com/citations?user=_swX_6kAAAAJ"
# -----------------------------------------------------------------------

# Co-author pages. Add a name here and it becomes a link wherever it appears.
# Leave someone out and their name simply renders as text.
PEOPLE = {
  "Anselm Hager":        "https://anselmhager.com/",
  "Christopher Roth":    "https://cproth.com/",
  "Johannes Hermle":     "https://sites.google.com/berkeley.edu/johannes/home",
  "Andreas Stegmann":    "https://www.andreas-stegmann.com",
  "Marc Witte":          "https://www.marcwitte.com/",
  "Tsegay Tekleselassie":"https://sites.google.com/view/tsegaytekleselassie",
  "Thiemo Fetzer":       "https://www.trfetzer.com/",
  "Robert Garlick":      "https://www.robgarlick.com/",
  "Kate Orkin":          "https://sites.google.com/site/kateorkin/home",
  "François Gerard":     "https://sites.google.com/site/fransgerard/home",
  "Fran&ccedil;ois Gerard": "https://sites.google.com/site/fransgerard/home",
  "Girum Abebe":         "https://www.girumabebe.com",
  "A. Stefano Caria":    "https://www.stefanocaria.com/",
  "Stefano Caria":       "https://www.stefanocaria.com/",
  "Ingo E. Isphording":  "https://sites.google.com/view/ingoeisphording/about-me",
  "Jonas Radbruch":      "https://sites.google.com/site/jonasradbruch01/",
  "Maria Balgova":       "https://sites.google.com/view/mariabalgova/research",
  "Andrea Kiss":         "https://www.andreakiss.net/",
  "Sara Spaziani":       "https://www.saraspaziani.com/home",
  "Cornelius Christian": "https://corneliuschristian.com/",
  "Stefano Fiorin":      "https://sites.google.com/site/stefanofiorineconomics/",
  "Damir Esenaliev":     "https://isdc.org/team/damir-esenaliev/",
  "Yuyu Chen":           "https://en.gsm.pku.edu.cn/faculty/chenyuyu/",
  "Xinjue Yao":          "https://xinjue-yao.com",
  "Jennifer Kades":      "https://jenniferkades.pythonanywhere.com",
  "Stefan Dercon":       "https://www.bsg.ox.ac.uk/people/stefan-dercon",
  "Pieter Gautier":      "https://sites.google.com/site/pietgautier/",
  "Francesco Losma":     "https://francescolosma.github.io",
  "Juanjuan Meng":       "https://sites.google.com/site/juanjuanmeng/research",
  "Yiting Chen":         "https://ycyitingchen.weebly.com",
  "Haoran He":           "https://bs.bnu.edu.cn/englishversion/facultyresearch/fulltimefaculty/azmsy/119708.html",
  "Qian Weng":           "http://slhr.ruc.edu.cn/English/Teacher_Home/WENG_Qian/index.htm",
}
# Surnames, for the Chinese pages where only the family name is printed.
# Full names stay available in zh too, so an ambiguous surname (two Chens) can
# be disambiguated by writing the full name in a_zh. A surname is only linked
# when it belongs to exactly one person.
SURNAMES = dict(PEOPLE)
_owners = {}
for _n, _u in PEOPLE.items():
    _owners.setdefault(_n.split()[-1], set()).add(_u)
for _n, _u in PEOPLE.items():
    _last = _n.split()[-1]
    if len(_owners[_last]) == 1 and _last not in SURNAMES:
        SURNAMES[_last] = _u

# Chinese coauthors are printed under their Chinese names on the zh pages.
ZH_NAMES = {
  "陈玉宇": PEOPLE["Yuyu Chen"],
  "姚心觉": PEOPLE["Xinjue Yao"],
  "孟涓涓": PEOPLE["Juanjuan Meng"],
  "陈依婷": PEOPLE["Yiting Chen"],
  "何浩然": PEOPLE["Haoran He"],
  "翁茜": PEOPLE["Qian Weng"],
}
SURNAMES.update(ZH_NAMES)

def linkify(text, lang):
    """Turn co-author names into links, longest match first."""
    table = SURNAMES if lang == "zh" else PEOPLE
    out, i = [], 0
    keys = sorted(table, key=len, reverse=True)
    while i < len(text):
        for k in keys:
            if text.startswith(k, i):
                nxt = text[i+len(k):i+len(k)+1]
                if nxt.isalpha():
                    continue
                out.append('<a class="who" href="%s" rel="noopener">%s</a>' % (table[k], k))
                i += len(k)
                break
        else:
            out.append(text[i]); i += 1
    return "".join(out)

NAV=[("","Home","首页"),("cv","CV","个人简历"),
     ("publications","Publications","发表论文"),
     ("work-in-progress","Work in Progress","在研工作"),
     ("teaching","Teaching","教学")]

def url(lang,slug):
    base="/zh/" if lang=="zh" else "/"
    return base+slug if slug else base

def head(lang,slug,title,desc):
    L="zh-Hans" if lang=="zh" else "en"
    alt = url("en" if lang=="zh" else "zh", slug)
    can = SITE+url(lang,slug)
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{can}">
<link rel="alternate" hreflang="en" href="{SITE}{url('en',slug)}">
<link rel="alternate" hreflang="zh-Hans" href="{SITE}{url('zh',slug)}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{can}">
<meta property="og:image" content="{SITE}/assets/photo.jpg">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def header(lang,slug):
    items=""
    for s,en,zh in NAV:
        cur=' aria-current="page"' if s==slug else ""
        items+=f'<a href="{url(lang,s)}"{cur}>{zh if lang=="zh" else en}</a>'
    en_cur=' aria-current="true"' if lang=="en" else ""
    zh_cur=' aria-current="true"' if lang=="zh" else ""
    return f'''<header class="head">
<a class="name" href="{url(lang,'')}">Lukas Hensel</a>
<div class="right">
<nav class="nav" aria-label="{'主导航' if lang=='zh' else 'Main'}">{items}</nav>
<div class="lang"><a href="{url('en',slug)}" hreflang="en"{en_cur}>EN</a><a href="{url('zh',slug)}" hreflang="zh-Hans"{zh_cur}>中文</a></div>
</div>
</header>
<main id="main">
'''

def _profiles(lang):
    zh = lang=="zh"
    out=[('Google Scholar', SCHOLAR),
         ('IZA','https://www.iza.org/en/people/fellows/27501/lukas-hensel'),
         ('<span class="nb">J-PAL</span>','https://www.povertyactionlab.org/invited-researchers')]
    if ORCID:  out.append(('ORCID','https://orcid.org/%s' % ORCID))
    if TWITTER:out.append(('Twitter','https://twitter.com/%s' % TWITTER))
    if BLUESKY:out.append(('Bluesky','https://bsky.app/profile/%s' % BLUESKY))
    links=['<a href="%s" rel="me noopener">%s</a>' % (u,n) for n,u in out]
    if zh:
        return "另见 " + "、".join(links) + "。"
    return "Also on " + ", ".join(links[:-1]) + " and " + links[-1] + "."

def footer(lang, profiles=True):
    if lang=="zh":
        place = "北京大学光华管理学院 · 北京"
    else:
        place = "Guanghua School of Management, Peking University, Beijing"
    prof = _profiles(lang) if profiles else ""
    return """</main>
<footer>
%s &nbsp;·&nbsp; <a href="mailto:%s">%s</a><br>
%s
</footer>
<script>
/* Copy buttons for citations. No external requests; if this does not run the
   text is still there to select. */
(function(){
  if(!navigator.clipboard) return;
  document.querySelectorAll("[data-copy]").forEach(function(b){
    b.hidden=false;
    b.addEventListener("click",function(){
      var box=b.parentNode, src=box.querySelector("pre")||box.querySelector("p");
      navigator.clipboard.writeText(src.innerText).then(function(){
        var t=b.textContent; b.textContent=b.dataset.done||"Copied"; b.dataset.done2=1;
        b.setAttribute("data-done","1");
        setTimeout(function(){b.textContent=t;b.removeAttribute("data-done");},1600);
      });
    });
  });
})();
</script>
</body>
</html>""" % (place, EMAIL, EMAIL, prof)

# ---------- citations ----------
import re, unicodedata, html as _html

def _plain(t):
    return _html.unescape(t)

def _names(p):
    """Ordered author list, Lukas included, alphabetical by surname (econ convention)."""
    if p.get("authors"):
        return list(p["authors"])
    raw = _plain(p["a_en"]).replace(" & ", ", ").replace(" and ", ", ")
    people = []
    for n in raw.split(","):
        n = re.sub(r"\s*\bet\s+al\.?\s*$", "", n.strip())
        if n: people.append(n)
    people.append("Lukas Hensel")
    seen, uniq = set(), []
    for n in people:
        if n not in seen:
            seen.add(n); uniq.append(n)
    return sorted(uniq, key=lambda n: n.split()[-1].lower())

def _split(n):
    parts = n.split()
    return " ".join(parts[:-1]), parts[-1]

def _ascii(t):
    return "".join(c for c in unicodedata.normalize("NFKD", t) if c.isalnum()).lower()

def _volpages(vs):
    if not vs: return ("","","")
    m = re.match(r"\s*(\d+)\s*(?:\((\d+)\))?\s*(?:,\s*(.+))?$", _plain(vs))
    if not m: return ("","","")
    vol, num = m.group(1) or "", m.group(2) or ""
    pages = (m.group(3) or "").strip().replace("–","--").replace("—","--")
    return (vol, num, pages)

def _year(p):
    if p.get("cite_year"): return str(p["cite_year"])
    y = _plain(p["y"])
    return y if y.isdigit() else ""

def _citation_venue(p):
    return _plain(p.get("cite_v", p.get("v", "")))

def formatted(p):
    people = _names(p)
    bits = []
    for i, n in enumerate(people):
        first, last = _split(n)
        bits.append(("%s, %s" % (last, first)) if i == 0 else n)
    if p.get("random_order"): who = " \u24e1 ".join(bits)
    elif p.get("etal"): who = ", ".join(bits) + ", et al"
    elif len(bits) == 1: who = bits[0]
    elif len(bits) == 2: who = "%s, and %s" % (bits[0], bits[1])
    else: who = ", ".join(bits[:-1]) + ", and " + bits[-1]
    yr = _year(p) or "n.d"          # the format string adds the final period
    t = _plain(p["t"])
    t = t if t[-1:] in "?!" else t + "."
    out = '%s. %s. “%s” %s' % (who, yr, t, _citation_venue(p))
    vol, num, pages = _volpages(p.get("vs"))
    if vol:
        out += " %s" % vol
        if num: out += " (%s)" % num
        if pages: out += ": %s" % pages.replace("--", "–")
    elif p.get("flag"):
        out += ", forthcoming"
    return out + "."

def bibtex(p):
    people = _names(p)
    auth = " and ".join("%s, %s" % (_split(n)[1], _split(n)[0]) for n in people)
    if p.get("etal"): auth += " and others"
    yr = _year(p); title = _plain(p["t"]); venue = _citation_venue(p)
    vol, num, pages = _volpages(p.get("vs"))
    word = next((w for w in re.findall(r"[A-Za-z]+", title)
                 if w.lower() not in ("the","a","an","and","of","in","on","for","from","to","about","evidence")), "paper")
    key = "%s%s%s" % (_ascii(_split(people[0])[1]), yr or "wp", _ascii(word))
    forthcoming = bool(p.get("flag"))
    series = re.match(r"^(IZA Discussion Paper)\s+(\d+)\b", venue)
    journal = series.group(1) if series else ("Working Paper" if venue.lower() == "working paper" else venue or "Working Paper")
    f = [("author", auth), ("title", "{%s}" % title), ("journal", journal)]
    if vol: f.append(("volume", vol))
    if num or series: f.append(("number", num or series.group(2)))
    if pages: f.append(("pages", pages))
    if yr: f.append(("year", yr))
    if forthcoming: f.append(("note", "Forthcoming"))
    if p.get("random_order"): f.append(("nameorder", "random"))
    w = max(len(k) for k,_ in f)
    return "@article{%s,\n%s\n}" % (key, ",\n".join("  %-*s = {%s}" % (w,k,v) for k,v in f))

# ---------- one entry ----------
BST = "https://ctan.org/pkg/econ-bst"

def entry(p,lang,cite=True):
    zh = lang=="zh"
    yr = p.get("yz",p["y"]) if zh else p["y"]
    a  = p.get("a_zh","") if zh else p.get("a_en","")
    au = (a if zh else "with "+a) if a else ""
    ven = p.get("vz",p["v"]) if zh else p["v"]
    vs = (" &middot; "+p["vs"]) if p.get("vs") and not zh else (", "+p["vs"] if p.get("vs") else "")
    flag = f'<span class="flag">{"即将发表" if zh else "Forthcoming"}</span>' if p.get("flag") else ""
    sep = "，" if zh else " &middot; "
    out=[f'<article class="entry"><div class="yr">{yr}</div><div>',
         f'<h2 class="ti">{p["t"]}</h2>',
         f'<p class="au">{(linkify(au, lang)+(sep if ven else "")) if au else ""}<b>{ven}</b>{vs}{flag}</p>']

    def panel(label, inner, extra=""):
        return (f'<details class="dd"><summary><span class="chip">'
                f'<span class="car">&#9656;</span>{label}</span></summary>'
                f'<div class="panel{extra}">{inner}</div></details>')

    # one row: read it, get it, cite it
    row = []
    if p.get("ab"):
        row.append(panel("摘要" if zh else "Abstract", f'<p>{p["ab"]}</p>'))
    for en, zh_lab, u in p["links"]:
        if u.startswith("REPLICATION_URL"):     # not supplied yet, see README
            continue
        ext = ' rel="noopener"' if u.startswith("http") else ""
        row.append(f'<a class="chip" href="{u}"{ext}>{zh_lab if zh else en}</a>')
    if cite and p.get("v"):
        copy_c = "复制" if zh else "Copy"
        bst_note = ("引用格式与 <a href=\"%s\" rel=\"noopener\">econ.bst</a> 一致。" % BST) if zh else \
                   ("Formatted for <a href=\"%s\" rel=\"noopener\">econ.bst</a>." % BST)
        rnd = ""
        if p.get("random_order"):
            rnd = ('<p class="fine">作者顺序为随机排列（AEA 作者顺序随机化工具），以 &#9441; 标示。</p>' if zh else
                   '<p class="fine">Author order was randomized using the AEA Author Randomization Tool, '
                   'marked with &#9441;.</p>')
        row.append(panel("引用格式" if zh else "Citation",
                         f'<p>{_html.escape(formatted(p))}</p>{rnd}'
                         f'<button class="copy" type="button" hidden data-copy>{copy_c}</button>', " cite"))
        # econ.bst is only worth pointing at where the randomized order needs it
        bst_line = f'<p class="fine">{bst_note}</p>' if p.get("random_order") else ""
        row.append(panel("BibTeX",
                         f'<pre>{_html.escape(bibtex(p))}</pre>'
                         f'{bst_line}'
                         f'<button class="copy" type="button" hidden data-copy>{copy_c}</button>'))
    if row:
        out.append('<div class="chips">'+"".join(row)+'</div>')

    # coverage
    if p.get("coverage"):
        links = " ".join(
            f'<a class="cov" href="{u}" rel="noopener">{zh_lab if zh else en}</a>'
            for en, zh_lab, u in p["coverage"])
        out.append(f'<p class="coverage"><span>{"媒体报道" if zh else "Coverage"}</span>{links}</p>')

    out.append('</div></article>')
    return "\n".join(out)

# Portrait plus the profile buttons underneath it.
# Drop an SVG at assets/icons/<key>.svg (orcid, scholar, twitter, bluesky) and it
# is used in place of the text label. The official marks are published by each
# service under its own brand terms, so they are not bundled here.
PROFILE_BUTTONS = [
    ("scholar",  "Google Scholar", SCHOLAR),
    ("orcid",    "ORCID",    "https://orcid.org/%s"        % ORCID    if ORCID    else ""),
    ("twitter",  "Twitter",  "https://twitter.com/%s"      % TWITTER  if TWITTER  else ""),
    ("bluesky",  "Bluesky",  "https://bsky.app/profile/%s" % BLUESKY  if BLUESKY  else ""),
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/%s/" % LINKEDIN if LINKEDIN else ""),
]

def _icon(key):
    """The logo file for this service, or None if it is not in assets/icons/."""
    for ext in ("svg", "png", "webp"):
        rel = "assets/icons/%s.%s" % (key, ext)
        if os.path.exists(rel):
            return "/" + rel
    return None

def portrait(lang):
    alt = "Lukas Hensel"
    items = []
    for key, label, url in PROFILE_BUTTONS:
        if not url: continue
        src = _icon(key)
        if src:
            inner = '<img src="%s" alt="" width="24" height="24" loading="lazy">' % src
            cls = ""
        else:
            inner, cls = label, ' class="txt"'
        items.append('<li><a href="%s"%s rel="me noopener" title="%s" aria-label="%s">%s</a></li>'
                     % (url, cls, label, label, inner))
    return ('<figure class="portrait">'
            '<img class="shot" src="/assets/photo.jpg" alt="%s" width="184" height="230">'
            '<ul class="profiles">%s</ul></figure>' % (alt, "".join(items)))

def office_hours_home_resume_script():
    return f'''<script>
(function () {{
  const beijingDate = new Date(Date.now() + 8 * 60 * 60 * 1000).toISOString().slice(0, 10);
  if (beijingDate < "{OFFICE_HOURS_HOME_HIDES}" || beijingDate >= "{OFFICE_HOURS_HOME_RESUMES}") {{
    document.getElementById("office-hours-home").hidden = false;
  }}
  if (beijingDate < "{OFFICE_HOURS_HOME_RESUMES}") {{
    document.getElementById("office-hours-travel-note").hidden = false;
  }}
}})();
</script>'''


def home(lang):
    if lang=="zh":
        return f"""<p class="lbl lead">北京大学 · 光华管理学院</p>
{portrait(lang)}
<p>我是北京大学光华管理学院经济学副教授，同时担任 <a class="lk nb" href="https://www.povertyactionlab.org/invited-researchers" rel="noopener">J-PAL</a> 特邀研究员与 <a class="lk" href="https://www.iza.org/en/people/fellows/27501/lukas-hensel" rel="noopener">IZA</a> 研究员。我的研究关注人们如何找到工作、如何留在工作岗位上，以及在失去工作之后如何应对。</p>
<p>我通过实地实验与大规模调查，通常与政府、企业和公益组织合作，研究三个方面的问题：求职者如何求职、雇主如何招聘；劳动者及其家庭如何承受失业带来的冲击，以及经济补偿金能在多大程度上缓解这种冲击；工作本身的条件，从管理者的水平到工作时间与工作稳定性，如何影响职业发展与身心状态。</p>
<p>另一条研究脉络关注政治参与，以及人们对同伴与对手的判断如何影响这些决定。</p>
<p>我的田野工作主要在埃塞俄比亚、南非、吉尔吉斯斯坦、中国与越南开展。</p>
<p>已发表的论文见<a class="lk" href="/zh/publications">发表论文</a>；工作论文与正在进行的田野项目见<a class="lk" href="/zh/work-in-progress">在研工作</a>。</p>

<h2 class="sec">博士申请</h2>
<p>博士招生由光华管理学院统一组织。我不能独立录取博士生，也不能出具录取通知书。</p>
<p>中国内地本科生请在光华的<a class="lk" href="https://www.gsm.pku.edu.cn/graduate/zsxx1/zsjz.htm" rel="noopener">研究生招生通知</a>页面关注全国优秀大学生学术夏令营通知（通常于入学前一年的 5 月发布）。持硕士学位的中国内地申请者请关注同一页面上的“申请—考核制”博士招生说明（通常于入学前一年的 10 月发布）。</p>
<p>对于持学士学位的国际申请者，研究型硕士（博士预备）项目是进入光华五年制博士培养项目的申请入口；持硕士学位的申请者可直接申请博士项目。请关注<a class="lk" href="https://iphd.gsm.pku.edu.cn/Admissions1/Application_Instructions.htm" rel="noopener">国际项目招生通知</a>中的相关公告（通常于入学前一年的 10 月发布）。</p>

<h2 class="sec">联系方式</h2>
<ul class="cvlist">
  <li><span>邮箱</span><div><a class="lk" href="mailto:{EMAIL}">{EMAIL}</a></div></li>
  <li id="office-hours-home" hidden><span>办公时间</span><div>{OFFICE_HOURS_ZH}<br>如果你想来，请<a class="lk" href="/zh/office-hours">在这里预约一个时段</a>。</div></li>
</ul>
<p id="office-hours-travel-note" class="meta" hidden>11 月 17 日和 24 日没有办公时间，12 月 1 日恢复。</p>
<p class="meta">学生如需推荐信，请先阅读<a class="lk" href="/zh/teaching#references">推荐信</a>一节；关于论文指导，请见<a class="lk" href="/zh/teaching#supervision">论文指导</a>一节。</p>{office_hours_home_resume_script()}"""
    return f"""<p class="lbl lead">Peking University &middot; Guanghua School of Management</p>
{portrait(lang)}
<p class="drop">I am an Associate Professor of Economics at the Guanghua School of Management, Peking University, a <a class="lk nb" href="https://www.povertyactionlab.org/invited-researchers" rel="noopener">J-PAL</a> Invited Researcher, and an <a class="lk" href="https://www.iza.org/en/people/fellows/27501/lukas-hensel" rel="noopener">IZA</a> Research Fellow. My research is about how people find work, stay in it, and cope when they lose it.</p>
<p>I run field experiments and large surveys, usually together with governments, firms, and NGOs, to study three things: how jobseekers search and how employers hire, how workers and their families absorb the shock of losing a job and how severance pay can soften it, and how workplace conditions, from the quality of managers to working hours and job security, shape careers and wellbeing.</p>
<p>A second strand of my work looks at political participation and how beliefs about peers and opponents shape it.</p>
<p>Most of my fieldwork is in Ethiopia, South Africa, Kyrgyzstan, China, and Vietnam.</p>
<p>Published articles are on <a class="lk" href="/publications">Publications</a>; drafts and field work still under way are on <a class="lk" href="/work-in-progress">Work in Progress</a>.</p>

<h2 class="sec">Prospective PhD students</h2>
<p>PhD admissions are handled centrally by Guanghua School of Management. I cannot independently admit PhD students or issue acceptance letters.</p>
<p>Mainland Chinese undergraduates should check the academic summer camp notice on Guanghua's <a class="lk" href="https://www.gsm.pku.edu.cn/graduate/zsxx1/zsjz.htm" rel="noopener">graduate admissions notices</a> page (usually published in May for next years' intake). Mainland Chinese applicants with a master's degree should watch the same page for the 申请—考核制 PhD admissions notice (usually published in October for next years' intake).</p>
<p>For international applicants with a bachelor's degree, the Research Master (Pre-doctoral) programme is the entry route into Guanghua's five-year PhD track. Those with a master's degree apply directly to the PhD programme. Watch the <a class="lk" href="https://iphd.gsm.pku.edu.cn/Admissions1/Application_Instructions.htm" rel="noopener">international admissions notices</a> for the relevant announcements (usually published in October for next years' intake).</p>

<h2 class="sec">Contact</h2>
<ul class="cvlist">
  <li><span>Email</span><div><a class="lk" href="mailto:{EMAIL}">{EMAIL}</a></div></li>
  <li id="office-hours-home" hidden><span>Office hours</span><div>{OFFICE_HOURS_EN}<br>Please book a slot in advance <a class="lk" href="https://lukashensel.com/office-hours">here</a>.</div></li>
</ul>
<p id="office-hours-travel-note" class="meta" hidden>There will be no office hours on 17 or 24 November. They resume on 1 December.</p>
<p class="meta">Students asking for a letter should read the <a class="lk" href="/teaching#references">Reference letters</a> section first; on thesis supervision, see <a class="lk" href="/teaching#supervision">Thesis supervision</a>.</p>{office_hours_home_resume_script()}"""

def office_hours(lang):
    if lang == "zh":
        return f'''<p class="lbl">北京大学 · 光华管理学院</p>
<h1>预约办公时间</h1>
<p>{OFFICE_HOURS_ZH}</p>
<p>请输入姓名和北京大学邮箱，查看可预约的时间。预约时请简要说明会面目的；如有需要，也可以附上文件。</p>
<p class="meta">如果这些时间都不方便，请<a class="lk" href="mailto:{EMAIL}">发邮件给我</a>。</p>
<section id="office-booking" data-lang="zh">
<form id="identity-form" class="booking-form" method="post" action="/api/office-hours/start">
<label for="visitor-name">姓名</label><input id="visitor-name" name="name" autocomplete="name" maxlength="120" required>
<label for="visitor-email">北京大学邮箱</label><input id="visitor-email" name="email" type="email" autocomplete="email" required>
<input class="booking-trap" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<button type="submit" class="cta">查看可预约时间</button></form>
<div id="identity-status" class="booking-status" role="status" aria-live="polite"></div>
<section id="booking-step" hidden><h2 class="sec">选择时间</h2>
<p class="meta">时间均为北京时间。每周一 20:00 截止预约次日的办公时间。</p>
<form id="booking-form" class="booking-form" method="post" action="/api/office-hours/book" enctype="multipart/form-data"><div id="booking-slots"></div>
<label for="meeting-purpose">会面目的</label>
<textarea id="meeting-purpose" name="purpose" rows="5" maxlength="2000" required></textarea>
<label for="meeting-files">附件（可选）</label>
<input id="meeting-files" name="attachments" type="file" multiple accept=".pdf,.docx,.png,.jpg,.jpeg">
<p class="meta">最多 3 个文件，每个不超过 10 MB。可上传 PDF、DOCX、PNG 或 JPEG。预约信息和附件会在会面 90 天后的下一次每周清理中删除。</p>
<button type="submit" class="cta">确认预约</button></form>
<div id="booking-status" class="booking-status" role="status" aria-live="polite"></div></section>
<section id="booking-receipt" class="booking-receipt" hidden aria-live="polite"></section>
</section><script src="/assets/office-hours.js?v={OFFICE_HOURS_JS_V}" defer></script>'''
    return f'''<p class="lbl">Peking University · Guanghua School of Management</p>
<h1>Sign up for office hours</h1>
<p>{OFFICE_HOURS_EN}</p>
<p>Enter your name and PKU email address to see available appointments. When booking, briefly explain what you would like to discuss. You may also attach files.</p>
<p class="meta">If you cannot make my office hours, please <a class="lk" href="mailto:{EMAIL}">reach out by email</a>.</p>
<section id="office-booking" data-lang="en">
<form id="identity-form" class="booking-form" method="post" action="/api/office-hours/start">
<label for="visitor-name">Name</label><input id="visitor-name" name="name" autocomplete="name" maxlength="120" required>
<label for="visitor-email">PKU email</label><input id="visitor-email" name="email" type="email" autocomplete="email" required>
<input class="booking-trap" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<button type="submit" class="cta">See available times</button></form>
<div id="identity-status" class="booking-status" role="status" aria-live="polite"></div>
<section id="booking-step" hidden><h2 class="sec">Choose a time</h2>
<p class="meta">All times are Beijing time. Bookings for Tuesday close at 20:00 on Monday.</p>
<form id="booking-form" class="booking-form" method="post" action="/api/office-hours/book" enctype="multipart/form-data"><div id="booking-slots"></div>
<label for="meeting-purpose">Purpose of meeting</label>
<textarea id="meeting-purpose" name="purpose" rows="5" maxlength="2000" required></textarea>
<label for="meeting-files">Attachments (optional)</label>
<input id="meeting-files" name="attachments" type="file" multiple accept=".pdf,.docx,.png,.jpg,.jpeg">
<p class="meta">Up to 3 files, 10 MB each. PDF, DOCX, PNG, or JPEG. Booking details and files are deleted in the weekly cleanup after 90 days.</p>
<button type="submit" class="cta">Confirm booking</button></form>
<div id="booking-status" class="booking-status" role="status" aria-live="polite"></div></section>
<section id="booking-receipt" class="booking-receipt" hidden aria-live="polite"></section>
</section><script src="/assets/office-hours.js?v={OFFICE_HOURS_JS_V}" defer></script>'''

def gender_survey():
    return '''<p class="lbl">Development Economics · Gender lecture</p>
<h1>Beliefs about gender roles</h1>
<p>This short survey asks for your own view and your estimate of your classmates' views. For each statement, estimate agreement across the whole class first, then separately among men and women. Please answer privately and submit once. There are no right answers.</p>
<p class="meta">No name, email address, account, cookie, IP address, or submission time is stored with your answers. Your individual response will not be shown in class.</p>
<form class="gender-survey" method="post" action="/api/gender-survey/submit" autocomplete="off">
  <section class="survey-item" aria-labelledby="career-title">
    <h2 id="career-title">Career priority</h2>
    <p class="survey-statement">“It is appropriate for a man to move to another city for his partner’s career, even if it slows his own.”</p>
    <fieldset><legend>Do you personally agree?</legend>
      <label><input type="radio" name="career_agree" value="agree" required> Agree</label>
      <label><input type="radio" name="career_agree" value="disagree" required> Disagree</label>
    </fieldset>
    <div class="survey-estimate-all">
      <label>What percentage of all students in this class do you think agree?<span class="survey-number"><input type="number" name="career_all" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
    </div>
    <p class="survey-breakdown">Now estimate separately:</p>
    <div class="survey-estimates">
      <label>What percentage of men in this class do you think agree?<span class="survey-number"><input type="number" name="career_men" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
      <label>What percentage of women in this class do you think agree?<span class="survey-number"><input type="number" name="career_women" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
    </div>
  </section>
  <section class="survey-item" aria-labelledby="childcare-title">
    <h2 id="childcare-title">Childcare and paid work</h2>
    <p class="survey-statement">“It is appropriate for a father to take primary responsibility for a young child while the mother works full time.”</p>
    <fieldset><legend>Do you personally agree?</legend>
      <label><input type="radio" name="childcare_agree" value="agree" required> Agree</label>
      <label><input type="radio" name="childcare_agree" value="disagree" required> Disagree</label>
    </fieldset>
    <div class="survey-estimate-all">
      <label>What percentage of all students in this class do you think agree?<span class="survey-number"><input type="number" name="childcare_all" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
    </div>
    <p class="survey-breakdown">Now estimate separately:</p>
    <div class="survey-estimates">
      <label>What percentage of men in this class do you think agree?<span class="survey-number"><input type="number" name="childcare_men" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
      <label>What percentage of women in this class do you think agree?<span class="survey-number"><input type="number" name="childcare_women" min="0" max="100" step="1" inputmode="numeric" required><span>%</span></span></label>
    </div>
  </section>
  <fieldset class="survey-gender"><legend>How do you describe your gender?</legend>
    <p class="meta">This lets us compare predictions with the responses of men and women in this class. You may choose “Prefer not to say.”</p>
    <label><input type="radio" name="respondent_gender" value="woman" required> Woman</label>
    <label><input type="radio" name="respondent_gender" value="man" required> Man</label>
    <label><input type="radio" name="respondent_gender" value="another" required> Another gender</label>
    <label><input type="radio" name="respondent_gender" value="prefer_not" required> Prefer not to say</label>
  </fieldset>
  <div class="booking-trap" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
  <button class="cta" type="submit">Submit anonymous response</button>
</form>'''

def office_hours_confirmed(lang):
    zh = lang == "zh"
    return f'''<p class="lbl">{'办公时间' if zh else 'Office hours'}</p>
<h1 id="confirmation-title" tabindex="-1">{'预约信息' if zh else 'Booking details'}</h1>
<p id="confirmation-missing" class="meta" role="status">{'此浏览器中没有预约确认信息。如果你刚刚提交了预约，请先' if zh else 'No booking confirmation is available in this browser. If you just submitted a booking, please '}<a class="lk" href="mailto:{EMAIL}">{'发邮件确认' if zh else 'email me'}</a>{'，不要重复预约。' if zh else ' before trying again.'}</p>
<section id="confirmation-details" class="booking-confirmation" data-lang="{'zh' if zh else 'en'}" hidden>
<p class="confirmation-success">{'预约成功' if zh else 'Your booking is confirmed'}</p>
<dl class="confirmation-facts">
<div><dt>{'日期和时间' if zh else 'Date and time'}</dt><dd id="confirmation-when"></dd></div>
<div><dt>{'地点' if zh else 'Location'}</dt><dd id="confirmation-location"></dd></div>
</dl>
<p class="confirmation-save">{'如果你想设置提醒，可以将这次预约加入日历。' if zh else "If you'd like a reminder, you can add this appointment to your calendar."}</p>
<button id="calendar-download" class="cta" type="button">{'下载日历文件（.ics）' if zh else 'Download calendar entry (.ics)'}</button>
<p class="meta">{'打开下载的文件，将预约加入日历。日历文件包含提前一天的提醒；系统不会另行发送确认邮件。' if zh else "Open the downloaded file to add the appointment to your calendar. It includes a reminder one day before; we won't send a separate confirmation email."}</p>
<p class="meta">{'如果无法按时参加，请' if zh else 'If you cannot attend, please '}<a class="lk" href="mailto:{EMAIL}">{'发邮件告诉我' if zh else 'email me'}</a>{'。' if zh else '.'}</p>
</section>
<script src="/assets/office-hours-confirmed.js?v={OFFICE_HOURS_CONFIRMED_JS_V}" defer></script>'''

def pubs(lang):
    lbl="期刊论文与其他写作" if lang=="zh" else "Journal articles and other writing"
    h="发表论文" if lang=="zh" else "Publications"
    g1="同行评议论文" if lang=="zh" else "Peer-reviewed"
    g2="非同行评议" if lang=="zh" else "Non-peer-reviewed"
    return (f'<p class="lbl">{lbl}</p>\n<h1>{h}</h1>\n'
            f'<p class="group">{g1}</p>\n<div class="entries">\n'+"\n".join(entry(p,lang) for p in PUBS)+"\n</div>\n"
            f'<p class="group">{g2}</p>\n<div class="entries">\n'+"\n".join(entry(p,lang,cite=False) for p in NPR)+"\n</div>")

def wip(lang):
    lbl="审稿中与田野进行中" if lang=="zh" else "Under review and in the field"
    h="在研工作" if lang=="zh" else "Work in Progress"
    g1="工作论文" if lang=="zh" else "Working papers"
    g2="进行中" if lang=="zh" else "In progress"
    return (f'<p class="lbl">{lbl}</p>\n<h1>{h}</h1>\n'
            f'<p class="group">{g1}</p>\n<div class="entries">\n'+"\n".join(entry(p,lang) for p in WPS)+"\n</div>\n"
            f'<p class="group">{g2}</p>\n<div class="entries">\n'+"\n".join(entry(p,lang,cite=False) for p in WIP)+"\n</div>")

def teaching(lang):
    if lang=="zh":
        return f"""<p class="lbl">北京大学光华管理学院</p>
<h1>教学与指导</h1>
<p>本页说明我在光华管理学院讲授的课程、论文指导的方式与要求，以及申请推荐信的流程。来信之前，请先阅读相关部分。</p>
<p class="meta">办公时间：{OFFICE_HOURS_ZH}<a class="lk" href="/zh/office-hours">预约 15 分钟会面</a>。如果这些时间都不方便，请<a class="lk" href="mailto:{EMAIL}">发邮件给我</a>。</p>
<p class="meta"><a class="lk" href="#courses">课程</a> · <a class="lk" href="#supervision">论文指导</a> · <a class="lk" href="#references">推荐信</a></p>

<h2 class="sec" id="courses">课程</h2>
<div class="courses">
  <div class="course"><div class="cname">发展经济学</div><div>
    <p class="cmeta">本科生与研究生 · 3 学分 · 2026 年秋季学期</p>
    <p>课程从发展、贫困与不平等的基本事实出发，回顾并批判性地讨论经济增长与贫困陷阱的基础理论，然后进入实证研究最活跃的若干领域：教育、迁移、劳动力市场、健康、信贷与企业、农业、扶贫项目、环境与气候，以及性别。贯穿全课程的是发展经济学常用的计量方法：随机对照试验、双重差分与断点回归，并用 Stata 做实际操作。研究生还需撰写并展示一份研究计划。</p>
  </div></div>
  <div class="course"><div class="cname">经管学术研讨会</div><div>
    <p class="cmeta">“未来领导者”国际本科项目 · 2 学分 · 2026 年秋季学期</p>
    <p>面向“未来领导者”国际本科项目的学生，目标是为本科毕业论文做好准备。课程采用讲授与学生报告相结合的形式，内容包括如何把兴趣转化为可研究的问题、如何使用学术数据库与梳理文献、如何收集与分析数据，以及如何撰写、引用与展示研究成果。</p>
  </div></div>
</div>
<p class="meta">课程大纲、阅读材料与作业通过北京大学教学网发布，选课学生可直接登录查看。</p>

<h2 class="sec" id="supervision">论文指导</h2>
<p>我指导本科、硕士与博士论文。指导全程使用英文，无法指导以中文写作的论文。</p>
<p>我的学生多研究应用经济学问题，并有较强的实证成分。近年的论文题目包括：地方法院的省级管理如何影响劳动争议与企业存续、工会如何影响企业减税红利的分配、美国医保扩大 GLP-1 药物覆盖的财政影响、肯尼亚创业培训体系的结构，以及人民币成为全球储备货币的前景。我看重的是你真正关心的问题，以及一条可信的回答路径，而不必贴近我自己的研究方向。</p>
<p><b>如何与我联系。</b>请来信说明你大致希望研究的方向。不必写成正式的开题报告；一段话，说明问题、你感兴趣的原因，以及设想使用的数据，即已足够。</p>
<p><b>拟申请博士生。</b>如果你考虑由我指导博士论文，请来信预约一次单独面谈。博士阶段对双方都是长期投入，值得当面谈一次，而非仅以邮件往来。</p>
<p class="meta">邮箱：<a class="lk" href="mailto:{EMAIL}">{EMAIL}</a>。</p>

<h2 class="sec" id="references">推荐信</h2>
<p class="group">我可以为谁写</p>
<p>我为我教过或指导过、并且能够具体评价其学术表现的学生撰写推荐信：修读过我的课程并取得良好成绩、由我指导完成论文、担任过我的研究助理，或所在年级由我担任班主任。</p>
<p>若以上均不适用，我所能写出的推荐信会失之空泛。一封来自真正了解你工作的老师的推荐信，对你的申请更有帮助。</p>

<p class="group">如何提出申请</p>
<p>请发邮件至 <a class="lk" href="mailto:{EMAIL}">{EMAIL}</a>，主题注明「推荐信申请」，<b>至少提前两周</b>，以最早的截止日期为准。请说明申请的项目或职位、每一封信的截止日期，以及提交方式：在线系统、邮件地址，或由你本人上传的文件。</p>

<p class="group">请随信附上</p>
<ul class="cvlist">
  <li><span>简历</span><div>最新版本</div></li>
  <li><span>成绩单</span><div>非正式版本即可</div></li>
  <li><span>个人陈述</span><div>草稿亦可；我需要了解你打算如何介绍自己</div></li>
  <li><span>希望我强调的内容</span><div>你在我课上完成的论文、参与的项目、获得的奖项，或其他材料中无法体现、而你希望我提及的背景</div></li>
</ul>

<p class="group">之后的流程</p>
<p>我会在数日内答复能否撰写。若我认为无法写出一封有分量的推荐信，我会直言相告，而不会写一封平淡的信；这对你更为有利。一旦应允，请在临近截止日期时提醒我一次，这样的提醒始终欢迎。</p>"""
    return f"""<p class="lbl">Guanghua School of Management</p>
<h1>Teaching and Supervision</h1>
<p>This page sets out the courses I teach at Guanghua, the terms on which I supervise theses, and the procedure for requesting a reference letter. Students are asked to read the relevant section before writing to me.</p>
<p class="meta">Office hours: {OFFICE_HOURS_EN} Please book a slot in advance <a class="lk" href="https://lukashensel.com/office-hours">here</a>. If you cannot make my office hours, please <a class="lk" href="mailto:{EMAIL}">reach out by email</a>.</p>
<p class="meta"><a class="lk" href="#courses">Courses</a> &middot; <a class="lk" href="#supervision">Thesis supervision</a> &middot; <a class="lk" href="#references">Reference letters</a></p>

<h2 class="sec" id="courses">Courses</h2>
<div class="courses">
  <div class="course"><div class="cname">Development Economics</div><div>
    <p class="cmeta">Undergraduate and graduate &middot; 3 credits &middot; Autumn 2026</p>
    <p>The course opens with the facts about development, poverty and inequality, then works through the basic theories of growth and poverty traps before turning to the areas where most of the empirical work happens: education, migration, labor markets, health, credit and firms, agriculture, poverty alleviation programs, environment and climate, and gender. Running alongside is the econometric toolkit development economists actually use, applied in Stata: randomized controlled trials, difference-in-differences, and regression discontinuity. Graduate students also draft and present a research proposal.</p>
  </div></div>
  <div class="course"><div class="cname">Research Seminar</div><div>
    <p class="cmeta">Future Leaders international undergraduate program &middot; 2 credits &middot; Autumn 2026</p>
    <p>For students in the Future Leaders international undergraduate program, and built to prepare you for your undergraduate thesis. It runs as a mix of short lectures and student presentations: turning an interest into a research question, finding your way around academic databases and existing literature, collecting and analyzing data, and writing, citing and presenting the result.</p>
  </div></div>
</div>
<p class="meta">Syllabi, readings, and problem sets are distributed through Peking University&rsquo;s course platform, which enrolled students can access directly.</p>

<h2 class="sec" id="supervision">Thesis supervision</h2>
<p>I supervise Bachelor, Master, and PhD theses. All supervision is conducted in English; I am not able to supervise a thesis written in Chinese.</p>
<p>Most of my students work on applied economics with a substantial empirical component. Recent theses have examined how provincial management of local courts shapes labor disputes and firm survival, how trade unions affect the distribution of corporate tax cut windfalls, the fiscal implications of extending Medicare coverage to GLP-1 drugs, the structure of the entrepreneurial training landscape in Kenya, and the prospects of the Renminbi as a global reserve currency. What matters is a question you care about and a credible strategy for answering it, not proximity to my own work.</p>
<p><b>Making contact.</b> Write to me with an outline of what you would like to work on. A formal proposal is not required; a paragraph stating the question, why it interests you, and the data you envisage using is sufficient.</p>
<p><b>Prospective PhD students.</b> If you are considering writing your doctorate under my supervision, please write to arrange an individual meeting. A doctorate is a long commitment on both sides and warrants a conversation rather than an exchange of emails.</p>
<p class="meta">Write to <a class="lk" href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2 class="sec" id="references">Reference letters</h2>
<p class="group">Whom I can write for</p>
<p>I write for students I have taught or supervised and whose work I can describe concretely: those who took one of my courses and performed well, wrote a thesis under my supervision, worked with me as a research assistant, or belonged to a cohort for which I served as cohort mentor (班主任).</p>
<p>Where none of these applies, any letter I could write would be thin. A specific letter from someone familiar with your work will serve you considerably better.</p>

<p class="group">How to request one</p>
<p>Write to <a class="lk" href="mailto:{EMAIL}">{EMAIL}</a> with &ldquo;Reference request&rdquo; in the subject line, <b>at least two weeks</b> before your earliest deadline. State what you are applying for, the deadline for each letter, and the method of submission: a portal, an email address, or a file you upload yourself.</p>

<p class="group">What to enclose</p>
<ul class="cvlist">
  <li><span>CV</span><div>Current version</div></li>
  <li><span>Transcript</span><div>An unofficial copy is fine</div></li>
  <li><span>Letter of motivation</span><div>A draft is fine; I need to see how you are describing yourself</div></li>
  <li><span>Anything to highlight</span><div>A paper you wrote for me, a project, an award, or context the rest of the file does not show</div></li>
</ul>

<p class="group">What follows</p>
<p>I will respond within a few days as to whether I am able to write. If I do not believe I can write a strong letter I will say so rather than send a lukewarm one, which serves you better. Once I have agreed, a single reminder as the deadline approaches is welcome.</p>"""

def cv(lang):
    if lang=="zh":
        return '''<p class="lbl">简历</p>
<h1>个人简历</h1>
<p><a class="cta" href="/cv.pdf">下载完整简历（PDF）</a></p>
<p class="group">现任职务</p>
<ul class="cvlist">
  <li><span>2026–</span><div>经济学副教授，北京大学光华管理学院</div></li>
  <li><span>2023–2026</span><div>经济学助理教授，北京大学光华管理学院</div></li>
  <li><span>2021–2023</span><div>博士后研究员，北京大学光华管理学院</div></li>
</ul>
<p class="group">学术兼职</p>
<ul class="cvlist">
  <li><span>&nbsp;</span><div><span class="nb">J-PAL</span> 特邀研究员</div></li>
  <li><span>&nbsp;</span><div>IZA 劳动经济研究所研究员</div></li>
</ul>
<p class="group">教育背景</p>
<ul class="cvlist">
  <li><span>牛津大学</span><div>经济学博士（DPhil）与硕士（MPhil）</div></li>
  <li><span>图宾根大学</span><div>国际经济学学士</div></li>
</ul>
<p class="meta">简历最后更新日期见 PDF 首页。</p>'''
    return '''<p class="lbl">Curriculum vitae</p>
<h1>CV</h1>
<p><a class="cta" href="/cv.pdf">Download the full CV (PDF)</a></p>
<p class="group">Positions</p>
<ul class="cvlist">
  <li><span>2026–</span><div>Associate Professor of Economics, Guanghua School of Management, Peking University</div></li>
  <li><span>2023–2026</span><div>Assistant Professor of Economics, Guanghua School of Management</div></li>
  <li><span>2021–2023</span><div>Postdoctoral Researcher, Guanghua School of Management</div></li>
</ul>
<p class="group">Affiliations</p>
<ul class="cvlist">
  <li><span>&nbsp;</span><div><span class="nb">J-PAL</span> Invited Researcher</div></li>
  <li><span>&nbsp;</span><div>IZA Research Fellow</div></li>
</ul>
<p class="group">Education</p>
<ul class="cvlist">
  <li><span>Oxford</span><div>DPhil and MPhil in Economics</div></li>
  <li><span>T&uuml;bingen</span><div>BSc in International Economics</div></li>
</ul>
<p class="meta">The PDF carries the date it was last revised.</p>'''

PAGES=[("", home, "Lukas Hensel", "Lukas Hensel，北京大学光华管理学院经济学副教授",
        "Associate Professor of Economics at Guanghua School of Management, Peking University. Field experiments on job search, hiring, job loss, and working conditions.",
        "北京大学光华管理学院经济学副教授。以实地实验研究求职与招聘、失业冲击与工作条件。"),
       ("publications", pubs, "Publications · Lukas Hensel", "发表论文 · Lukas Hensel",
        "Peer-reviewed articles by Lukas Hensel, with abstracts, ungated versions, and replication packages.",
        "Lukas Hensel 的同行评议论文，附摘要、免费版本与复现材料。"),
       ("work-in-progress", wip, "Work in Progress · Lukas Hensel", "在研工作 · Lukas Hensel",
        "Working papers and field projects in progress.", "工作论文与正在进行的田野项目。"),
       ("teaching", teaching, "Teaching and Supervision · Lukas Hensel", "教学与指导 · Lukas Hensel",
        "Courses at Guanghua, thesis supervision, and how to request a reference letter.",
        "在光华管理学院讲授的课程、论文指导，以及推荐信的申请流程。"),
       ("cv", cv, "CV · Lukas Hensel", "个人简历 · Lukas Hensel",
        "Positions, affiliations, and education. Full CV as a PDF.", "任职经历、学术兼职与教育背景，完整简历见 PDF。"),
       ("office-hours", office_hours, "Office hours sign-up · Lukas Hensel", "预约办公时间 · Lukas Hensel",
        "Book a 15-minute office-hours appointment with Lukas Hensel at Guanghua.",
        "预约北京大学光华管理学院的 15 分钟办公时间。")]

def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    io.open(path,"w",encoding="utf-8").write(text)

n=0
for slug, fn, t_en, t_zh, d_en, d_zh in PAGES:
    for lang in ("en","zh"):
        title = t_zh if lang=="zh" else t_en
        desc  = d_zh if lang=="zh" else d_en
        html  = head(lang,slug,title,desc)+header(lang,slug)+fn(lang)+footer(lang, profiles=(slug!=""))
        out = ("zh/" if lang=="zh" else "")+((slug+".html") if slug else "index.html")
        write(out, html); n+=1

# Course survey is shared directly with students, not listed in navigation or sitemap.
survey_slug = "gender-survey"
survey_page = head("en", survey_slug, "Gender lecture survey · Lukas Hensel",
                   "Anonymous Development Economics class survey about gender-role beliefs.")
survey_page = survey_page.replace('<meta charset="utf-8">',
    '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
write("gender-survey.html", survey_page + header("en", survey_slug) + gender_survey()
      + footer("en", profiles=False)); n += 1
write("zh/gender-survey.html",
      '<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
      '<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/gender-survey">'
      '<link rel="canonical" href="%s/gender-survey"><title>Gender lecture survey</title></head>'
      '<body><p><a href="/gender-survey">Open the survey in English</a>.</p>'
      '<script>location.replace("/gender-survey")</script></body></html>' % SITE); n += 1
thanks = head("en", "gender-survey-confirmed", "Survey response · Lukas Hensel", "")
thanks = thanks.replace('<meta charset="utf-8">',
    '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
thanks += header("en", "gender-survey-confirmed")
thanks += '<p class="lbl">Development Economics · Gender lecture</p><h1>Thank you</h1><p>Your response has been saved.</p>'
thanks += footer("en", profiles=False)
write("gender-survey-confirmed.html", thanks); n += 1
write("zh/gender-survey-confirmed.html",
      '<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
      '<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/gender-survey-confirmed">'
      '<link rel="canonical" href="%s/gender-survey-confirmed"><title>Survey response</title></head>'
      '<body><p><a href="/gender-survey-confirmed">View the confirmation in English</a>.</p>'
      '<script>location.replace("/gender-survey-confirmed")</script></body></html>' % SITE); n += 1

# The receipt is reached only after a successful booking. It is deliberately
# omitted from the sitemap and shows no confirmation on a direct visit.
for lang in ("en", "zh"):
    slug = "office-hours-confirmed"
    title = "预约确认 · Lukas Hensel" if lang == "zh" else "Office hours confirmation · Lukas Hensel"
    page = head(lang, slug, title, "").replace('<meta charset="utf-8">',
        '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    page += header(lang, slug) + office_hours_confirmed(lang) + footer(lang, profiles=False)
    write(("zh/" if lang == "zh" else "") + slug + ".html", page); n += 1

# 404
for lang in ("en","zh"):
    msg = ("<h1>页面不存在</h1><p>你要找的页面已被移动或从未存在。请从<a class=\"lk\" href=\"/zh/\">首页</a>重新开始。</p>"
           if lang=="zh" else
           "<h1>Page not found</h1><p>The page you asked for has moved or never existed. Start again from the <a class=\"lk\" href=\"/\">home page</a>.</p>")
    html = head(lang,"","Page not found · Lukas Hensel" if lang=="en" else "页面不存在 · Lukas Hensel","")+header(lang,"")+msg+footer(lang)
    write(("zh/404.html" if lang=="zh" else "404.html"), html); n+=1

# /references was folded into /teaching#references. The old URL stays alive as a
# redirect stub so links already given to students keep working.
def redirect_stub(lang):
    target = "/zh/teaching#references" if lang=="zh" else "/teaching#references"
    title  = "推荐信 · Lukas Hensel" if lang=="zh" else "Reference letters · Lukas Hensel"
    body   = ('<p>本页已并入<a href="%s">教学与指导</a>页面。</p>' % target if lang=="zh"
              else '<p>This page has moved to <a href="%s">Teaching and Supervision</a>.</p>' % target)
    return ('<!doctype html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="robots" content="noindex">\n'
            '<meta http-equiv="refresh" content="0; url=%s">\n'
            '<link rel="canonical" href="%s%s">\n<title>%s</title>\n</head>\n<body>\n%s\n'
            '<script>location.replace("%s")</script>\n</body>\n</html>\n'
            % ("zh-Hans" if lang=="zh" else "en", target,
               SITE, url(lang,"teaching"), title, body, target))

write("references.html", redirect_stub("en"))
write("zh/references.html", redirect_stub("zh"))
n+=2

# Travel notes for visiting academics. English only and unlisted for now: not in
# the menu or the sitemap, and marked noindex. /zh/visiting redirects here.
def visiting(lang):
    return f"""<p class="lbl lead">For visiting academics</p>
<h1>Visiting Beijing</h1>
<p>Colleagues who come to Guanghua for a seminar or a longer visit tend to ask me the same questions, so I have collected my answers here. Most of this is about the first 48 hours: getting paid, getting online, and getting around. Rules change often, so please double-check anything official before you travel.</p>
<p class="meta"><b>The working visit:</b> <a class="lk" href="#entry">Entry</a> &middot; <a class="lk" href="#apps">Apps</a> &middot; <a class="lk" href="#phone">Phone number</a> &middot; <a class="lk" href="#online">Getting online</a> &middot; <a class="lk" href="#booking">Booking</a> &middot; <a class="lk" href="#talks">Other places to present</a><br><b>Tourism:</b> <a class="lk" href="#sights">Sightseeing</a> &middot; <a class="lk" href="#food">Food</a></p>

<h2 class="part" id="work">The working visit</h2>
<h2 class="sec" id="entry">Entry</h2>
<p>Citizens of a long list of countries, including most of the EU, the UK, Switzerland, Norway, Japan, Korea, Australia, New Zealand and Canada, can currently enter China without a visa for up to 30 days for business, tourism, visits and exchanges. Giving a seminar falls under this. The policy currently runs until the end of 2026 and has been extended several times, but check before you book.</p>
<p>US citizens are not on that list, but can use the 240-hour (10-day) visa-free transit if they arrive from one country and leave for a different third country, for example flying in from Tokyo and out to Singapore. Otherwise a regular visa is needed. If you need an invitation letter from Guanghua, let me know early.</p>
<p class="meta">Official source: <a class="lk" href="https://en.nia.gov.cn/">National Immigration Administration</a>.</p>

<h2 class="sec" id="apps">Apps to set up before you leave</h2>
<ul class="cvlist">
  <li><span>WeChat</span><div>How everyone here communicates. Colleagues, students and hosts will ask to add you rather than exchange emails or phone numbers. Create the account at home; new accounts sometimes need an existing user to confirm them.</div></li>
  <li><span>Alipay</span><div>How everyone here pays. Link your Visa or Mastercard, verify your identity with your passport, and make a small test payment before you fly. Street food, taxis, museum shops and vending machines all work with it. Payments with a foreign card may carry a small fee on larger amounts. WeChat Pay works the same way and is a good backup.</div></li>
  <li><span>DiDi</span><div>For taxis. Available as its own app with an English interface, or inside Alipay, and it charges your linked card.</div></li>
  <li><span>Maps</span><div>Google Maps is unreliable here. Apple Maps works well in Beijing; Amap (高德地图) is what locals use.</div></li>
</ul>
<p><b>Real-name verification is mandatory.</b> Both WeChat and Alipay require you to verify your identity, usually by uploading your passport and completing a face scan, before you can pay or use most features. For foreigners this step sometimes fails, for example because the name on the passport is formatted differently or the face match does not go through, and it can take a day or two to resolve through customer service. Do it at home well before you leave, and set up both apps so that one still works if the other gets stuck.</p>
<p>Hotels and larger restaurants still take international cards, and a little cash never hurts, but small shops and stalls often only have a QR code.</p>

<h2 class="sec" id="phone">A local phone number</h2>
<p>Many services in China verify your identity through a Chinese mobile number, and a roaming or travel eSIM number will not pass. You will notice this sooner than you think: some vending machines at the airport, shared bikes, and a number of ticketing and delivery apps all ask for one.</p>
<p>If you stay for more than a few days, it is worth picking up a prepaid SIM from China Mobile or China Unicom. Both have counters in the arrivals halls at Capital (PEK) and Daxing (PKX) airports, and you need only your passport. Most phones take a second SIM or eSIM, so you can keep your home number running alongside.</p>

<h2 class="sec" id="online">Getting online</h2>
<p>Google (including Gmail, Scholar and Drive), Slack, WhatsApp and many news sites are blocked in mainland China, and a Chinese SIM or hotel wifi will not reach them. This matters more than people expect for a working visit: slides in Google Drive, co-author chats, and journal portals that load Google scripts.</p>
<ul class="cvlist">
  <li><span>Home university</span><div>Most universities offer a VPN for staff. Install it and test it before you leave, and make sure you can log in without a code sent to an app you cannot reach from here.</div></li>
  <li><span>Roaming</span><div>Mobile data roaming on your home SIM is routed through your home network, so it generally works as it would at home. It is the simplest fallback. Many travel eSIMs behave the same way.</div></li>
</ul>
<p>A combination works well: a local SIM for verification codes and local apps, and roaming or a travel eSIM for everything else. Download what you need (slides, papers, offline maps) before you board.</p>

<h2 class="sec" id="booking">Booking</h2>
<p><a class="lk" href="https://www.trip.com/">Trip.com</a> is reliable for hotels, domestic flights, high-speed trains and many attraction tickets. It is in English, takes foreign cards, and handles the passport details that train and museum tickets require.</p>

<h2 class="sec" id="talks">Other places to present</h2>
<p>If you are coming all this way, it is worth adding a talk or two. Economics departments and business schools in China host many international speakers and are generally glad to add a seminar on short notice. I am happy to put you in touch.</p>
<ul class="cvlist">
  <li><span>Beijing</span><div>Tsinghua University and Renmin University are both a short taxi ride from Guanghua, so two talks in a day or two are easy to arrange.</div></li>
  <li><span>Shenzhen</span><div>Peking University HSBC Business School (PHBS), about three and a half hours by plane.</div></li>
  <li><span>Shanghai</span><div>Fudan University, Shanghai Jiao Tong University and the Shanghai University of Finance and Economics. The high-speed train from Beijing takes four and a half to six hours and is often more pleasant than flying.</div></li>
</ul>

<h2 class="part" id="tourism">Tourism</h2>
<p>If you have a free day or two, these are the things I recommend to every visitor.</p>

<h2 class="sec" id="sights">Sightseeing</h2>
<ul class="cvlist">
  <li><span>Forbidden City</span><div>Tickets are real-name, bought online in advance with your passport number, and sell out for weekends and holidays, so book as soon as your dates are fixed. Closed on Mondays. I strongly recommend booking a guide: the palace is vast, the signage explains little, and a good guide turns a long walk through courtyards into the story of how the empire was run. English-speaking guides can be booked through Trip.com or your hotel. Afterwards, climb the hill in Jingshan Park just to the north for the view back over the palace roofs.</div></li>
  <li><span>Great Wall</span><div>Go to Mutianyu rather than Badaling. It is about 90 minutes by car, far less crowded, beautifully restored and set in wooded hills. A cable car takes you up, and a toboggan takes you down if you like. Leave early and book a car for the day through DiDi or your hotel.</div></li>
  <li><span>Summer Palace</span><div>The imperial gardens around Kunming Lake, a short taxi ride from Peking University. Plan half a day.</div></li>
  <li><span>Old Summer Palace</span><div>Yuanmingyuan, right next to campus. Lakes, willows and the ruins of the European-style palaces. Quieter than the Summer Palace and my recommendation for a stroll on a free morning before a seminar.</div></li>
</ul>

<h2 class="sec" id="food">Food</h2>
<ul class="cvlist">
  <li><span>Peking duck</span><div>The one meal not to miss. Siji Minfu (四季民福) is popular with locals and visitors alike; expect a queue or book ahead.</div></li>
  <li><span>Hot pot</span><div>Beijing-style copper pot lamb hot pot (铜锅涮肉) is a local favorite, especially once it gets cold.</div></li>
  <li><span>Breakfast</span><div>Try a jianbing (煎饼), a savory crepe made to order at street stalls, usually paid by QR code.</div></li>
  <li><span>Regional</span><div>Beijing has excellent restaurants from all over China. Yunnan and Xinjiang places are good choices for a group.</div></li>
</ul>
<p>Menus with pictures are common, and the camera translation in most translation apps handles the rest.</p>

<p class="meta">Questions not answered here? Write to <a class="lk" href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""

page = head("en","visiting","Visiting Beijing · Lukas Hensel","").replace('<meta charset="utf-8">',
        '<meta charset="utf-8">\n<meta name="robots" content="noindex">',1)
page += header("en","visiting")+visiting("en")+footer("en", profiles=False)
write("visiting.html", page); n+=1
# English only: the language toggle's /zh/visiting points back to the English page.
write("zh/visiting.html", ('<!doctype html>\n<html lang="zh-Hans">\n<head>\n<meta charset="utf-8">\n'
      '<meta name="robots" content="noindex">\n<meta http-equiv="refresh" content="0; url=/visiting">\n'
      '<link rel="canonical" href="%s/visiting">\n<title>Visiting Beijing · Lukas Hensel</title>\n</head>\n'
      '<body>\n<p>本页仅提供英文版：<a href="/visiting">Visiting Beijing</a>。</p>\n'
      '<script>location.replace("/visiting")</script>\n</body>\n</html>\n') % SITE); n+=1

# robots + sitemap
write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /stats/\nDisallow: /signups/\nDisallow: /api/office-hours/\nDisallow: /api/gender-survey/\n\nSitemap: %s/sitemap.xml\n" % SITE)
urls=[]
for slug,_,_,_,_,_ in PAGES:
    for lang in ("en","zh"):
        urls.append(SITE+url(lang,slug))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm+="".join('  <url><loc>%s</loc></url>\n'%u for u in urls)+'</urlset>\n'
write("sitemap.xml", sm)
print("wrote", n, "pages")

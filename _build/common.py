"""Shared layout + helpers for the static site generator."""
import html as _html
import time as _time
VER = _time.strftime("%Y%m%d%H%M")

SITE = "https://tarekmjb.github.io/tmedjoub.github.io/"
EMAIL = "tarek.medjoub@outlook.fr"
LINKEDIN = "https://linkedin.com/in/tarek-medjoub"


def esc(s):
    return _html.escape(s, quote=True)


class L:
    """Language context. t(en, fr) picks the right string."""

    def __init__(self, lang):
        self.lang = lang

    def t(self, en, fr):
        return en if self.lang == "en" else fr


def out_path(lang, path):
    return ("fr/" if lang == "fr" else "") + path


def root_of(lang, path):
    return "../" * out_path(lang, path).count("/")


HEAD_THEME = (
    "<script>(function(){try{localStorage.removeItem('tm-theme');var t=sessionStorage.getItem('tm-theme');"
    "if(t!=='dark')t='light';"
    "document.documentElement.dataset.theme=t;}catch(e){}})();</script>"
)

FAVICON = "assets/img/favicon.svg"


def layout(lang, path, title, desc, body, *, home=False, doc=False, extra_js="", jsonld="", noindex=False, alt_path=None):
    x = L(lang)
    t = x.t
    root = root_of(lang, path)
    lp = "fr/" if lang == "fr" else ""
    alt_path = alt_path or path
    en_href = root + alt_path if lang == "en" else root + alt_path
    fr_href = root + "fr/" + alt_path
    if lang == "en":
        en_href, fr_href = root + path, root + "fr/" + alt_path
    else:
        en_href, fr_href = root + alt_path, root + "fr/" + path
    canon = SITE + out_path(lang, path)
    home_href = "" if home else root + lp + "index.html"

    def a(anchor):
        return f"{home_href}#{anchor}"

    nav_items = [
        ("about", t("About", "À propos")),
        ("services", "Services"),
        ("stack", t("Skills", "Compétences")),
        ("experience", t("Experience", "Expérience")),
        ("projects", t("Projects", "Projets")),
        ("labs", "Labs"),
        ("certs", t("Certs", "Certifs")),
        ("resume", "CV"),
        ("contact", "Contact"),
    ]
    from chrome import header as _hdr, utility_bar, footer
    mega = _hdr(x, root, lp, home)
    nav = "\n".join(f'      <a href="{a(i)}">{lbl}</a>' for i, lbl in nav_items)
    nav += f'\n      <a href="{root + lp}tools.html" class="nav-tools">{t("Toolkit", "Outils")}</a>'
    og_img = SITE + "assets/img/og-image.png"
    if lang == "fr":
        body = body.replace('<button type="button">copy</button>', '<button type="button">copier</button>')
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}" data-theme="light" data-root="{root}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Tarek Medjoub">
{robots}
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}{alt_path if lang == 'fr' else path}">
<link rel="alternate" hreflang="fr" href="{SITE}fr/{path if lang == 'fr' else alt_path}">
<link rel="alternate" hreflang="x-default" href="{SITE}{alt_path if lang == 'fr' else path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'fr_FR' if lang == 'fr' else 'en_GB'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" type="image/svg+xml" href="{root}{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/main.css?v={VER}">
{HEAD_THEME}
{jsonld}
</head>
<body>
<a class="skip" href="#main">{t('Skip to content', 'Aller au contenu')}</a>
{'<div class="progress" aria-hidden="true"></div>' if doc else ''}
{utility_bar(x, en_href, fr_href, lang)}
<header class="bar">
  <div class="wrap">
    <a href="{root + lp + 'index.html' if not home else '#top'}" class="brand" aria-label="Tarek Medjoub · {t('home', 'accueil')}"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true"><path d="M7 10h11M12.5 10v13M17 23V13l4.5 5 4.5-5v10" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="7" cy="10" r="2.1" fill="currentColor"/><circle cx="12.5" cy="23" r="2.1" fill="currentColor"/><circle cx="21.5" cy="18" r="2.1" fill="#38bdf8"/><circle cx="26" cy="23" r="2.1" fill="currentColor"/></svg></span><span class="brand-txt">Tarek Medjoub<small>{t('Network · Security · Cloud', 'Réseaux · Sécurité · Cloud')}</small></span></a>
    <nav class="links" id="nav" aria-label="{t('Main', 'Principale')}">
      <ul class="mm-list">{mega}</ul>
    </nav>
    <div class="tools">
      <button class="search-btn" id="searchBtn" type="button" aria-label="{t('Search the site', 'Rechercher sur le site')}" aria-haspopup="dialog"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg><span>{t('Search', 'Rechercher')}</span><kbd>Ctrl K</kbd></button>
      <button class="btn-ico" id="themeBtn" title="{t('Toggle theme', 'Changer de thème')}" aria-label="{t('Toggle light/dark theme', 'Basculer thème clair/sombre')}"><svg class="i-moon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="i-sun" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
      <a class="btn primary btn-sm hdr-cta" href="{root + lp}contact.html">{t('Contact me', 'Me contacter')}</a>
      <button class="btn-ico menu-btn" id="menuBtn" aria-label="Menu" aria-expanded="false" aria-controls="nav"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </div>
</header>
<div class="sd-back" id="sdBack" hidden>
  <div class="sd" role="dialog" aria-modal="true" aria-label="{t('Search', 'Recherche')}">
    <div class="sd-in"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
      <input id="sdIn" type="search" autocomplete="off" spellcheck="false" placeholder="{t('Search case studies, labs, tools, topics…', 'Rechercher études de cas, labs, outils, sujets…')}" aria-label="{t('Search', 'Recherche')}" aria-controls="sdRes" aria-autocomplete="list">
      <button class="sd-x" id="sdClose" type="button" aria-label="{t('Close search', 'Fermer la recherche')}">Esc</button></div>
    <div class="sd-res" id="sdRes" role="listbox" aria-label="{t('Results', 'Résultats')}"></div>
    <div class="sd-foot"><span><kbd>↑</kbd><kbd>↓</kbd> {t('navigate', 'naviguer')}</span><span><kbd>Enter</kbd> {t('open', 'ouvrir')}</span><span><kbd>Esc</kbd> {t('close', 'fermer')}</span></div>
  </div>
</div>

<main id="main">
{body}
</main>

{footer(x, root, lp, home)}

<button class="totop" id="toTop" type="button" aria-label="{t('Back to top', 'Retour en haut')}" title="{t('Back to top', 'Retour en haut')}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg><span>{t('top', 'haut')}</span></button>
<button class="fab" id="fab" aria-label="{t('Open interactive console', 'Ouvrir la console interactive')}" title="{t('Console (press ` to toggle)', 'Console (touche ` pour ouvrir)')}"><b>&gt;_</b></button>
<div class="con-back" id="conBack" role="dialog" aria-modal="true" aria-label="{t('Interactive console', 'Console interactive')}">
  <div class="con">
    <div class="term-head"><div class="dots"><i></i><i></i><i></i></div><span>tarek@medjoub · {t('interactive console', 'console interactive')}</span><span class="con-hint">{t('esc to close', 'échap pour fermer')}</span><button class="con-x" id="conClose" type="button" aria-label="{t('Close console', 'Fermer la console')}" title="{t('Close', 'Fermer')}">✕</button></div>
    <div class="con-out" id="conOut"></div>
    <div class="con-sug" id="conSug"></div>
    <div class="con-in"><span class="p">guest@portfolio:~$</span><input id="conIn" autocomplete="off" spellcheck="false" aria-label="{t('Command', 'Commande')}"></div>
  </div>
</div>
<div class="toast" id="toast" role="status"></div>
<script src="{root}assets/js/search-index.js?v={VER}" defer></script>
<script src="{root}assets/js/main.js?v={VER}" defer></script>
{extra_js}
</body>
</html>
"""


# ───────── content helpers ─────────

def code(title, text, lang_label=""):
    return f"""<div class="code"><div class="ch"><span>{esc(title)}</span><button type="button">copy</button></div><pre>{esc(text.strip(chr(10)))}</pre></div>"""


def table(headers, rows):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl-wrap"><table class="t"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def bullets(items):
    return '<ul class="bul">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step"><div><h4>{h}</h4><p>{p}</p></div></div>' for h, p in items) + "</div>"


def dcards(items):
    return '<div class="dgrid">' + "".join(
        f'<div class="dcard">{f"<span class=why>{w}</span>" if w else ""}<b>{h}</b><span>{p}</span></div>' for w, h, p in items) + "</div>"


def note(txt):
    return f'<div class="note"><div>{txt}</div></div>'


def topo_svg(nodes, links, w=640, h=300, zones=(), caption=""):
    """nodes: (id, label, sub, x, y, kind) ; links: (a, b, label, cls) ; zones: (x,y,w,h,label)"""
    pos = {n[0]: n for n in nodes}
    out = [f'<figure class="figure topo-fig"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(caption)}">']
    for zx, zy, zw, zh, zl in zones:
        out.append(f'<rect class="zone" x="{zx}" y="{zy}" width="{zw}" height="{zh}" rx="10"/><text class="zt" x="{zx + 10}" y="{zy + 16}">{esc(zl)}</text>')
    for a, b, lbl, cls in links:
        A, B = pos[a], pos[b]
        out.append(f'<line class="lk {cls}" x1="{A[3]}" y1="{A[4]}" x2="{B[3]}" y2="{B[4]}"/>')
        if lbl:
            mx, my = (A[3] + B[3]) / 2, (A[4] + B[4]) / 2
            out.append(f'<text class="lt" x="{mx + 6:.0f}" y="{my - 5:.0f}">{esc(lbl)}</text>')
    for nid, lbl, sub, x, y, kind in nodes:
        bw = max(78, 8 * max(len(lbl), int(len(sub) * .75)) + 18)
        out.append(f'<g class="nd {kind}" transform="translate({x - bw / 2:.0f},{y - 17})"><rect width="{bw}" height="34" rx="6"/>'
                   f'<text x="9" y="15">{esc(lbl)}</text><text class="s" x="9" y="27">{esc(sub)}</text></g>')
    out.append("</svg>")
    if caption:
        out.append(f"<figcaption>{esc(caption)}</figcaption>")
    out.append("</figure>")
    return "".join(out)


def doc_page(x, *, crumbs, kicker, title, summary, metas, kpis, sections, pn, status=None, back=None, related=None):
    """Generic case-study / lab page body. sections: list of (id, toc_label, html)."""
    t = x.t
    crumb = '<span class="sep">/</span>'.join(crumbs)
    import re as _re
    _txt = _re.sub(r"<pre>.*?</pre>", " ", "".join(h for _, _, h in sections), flags=_re.S)
    _mins = max(2, round(len(_re.sub(r"<[^>]+>", " ", _txt).split()) / 220))
    metas = list(metas) + [(t("Reading time:", "Lecture :"), f"{_mins} min")]
    meta = "".join(f'<span class="meta">{k}<b>{v}</b></span>' for k, v in metas)
    kp = ""
    if kpis:
        kp = '<div class="kpis">' + "".join(f'<div class="kpi"><b>{a}</b><span>{b}</span></div>' for a, b in kpis) + "</div>"
    toc = "".join(f'<a href="#{i}">{lbl}</a>' for i, lbl, _ in sections)
    secs = "".join(f'<section id="{i}">{h}</section>' for i, _, h in sections)
    st = f'<div style="margin-top:14px">{status}</div>' if status else ""
    pnh = ""
    if pn:
        (pl, ph), (nl, nh) = pn
        pnh = (f'<div class="pn"><a href="{ph}"><small>← {t("previous", "précédent")}</small><span>{pl}</span></a>'
               f'<a class="r" href="{nh}"><small>{t("next", "suivant")} →</small><span>{nl}</span></a></div>')
    back_top = back_end = ""
    if back:
        bh, bl = back
        back_top = f'<a class="back-btn" href="{bh}">← {bl}</a>'
        back_end = (f'<div class="end-nav"><a class="back-btn" href="{bh}">← {bl}</a>'
                    f'<a class="back-btn" href="#top" data-top>↑ {t("Back to top", "Retour en haut")}</a></div>')
    _home = back[0].split("#")[0] if back else "index.html"
    toc_cta = (f'<div class="toc-cta"><b>{t("Need this on your network?", "Besoin de ça sur votre réseau ?")}</b>'
               f'<p>{t("I can audit, design or migrate it for you.", "Je peux l’auditer, le concevoir ou le migrer pour vous.")}</p>'
               f'<a class="btn primary btn-sm" href="{_home.rsplit("/", 1)[0] + "/" if "/" in _home else ""}contact.html">{t("Contact me", "Me contacter")}</a></div>')
    rel = ""
    if related:
        rel = (f'<section class="related"><div class="wrap"><div class="kicker">{t("Keep exploring", "Continuer la découverte")}</div><h2>{t("Discover more", "Pour aller plus loin")}</h2><div class="rel-grid">'
               + "".join(f'<a class="rel-card" href="{h}"><span class="rel-type">{ty}</span><b>{ti}</b><span class="rel-desc">{de}</span><span class="rel-go">{t("Explore", "Découvrir")} →</span></a>' for ty, ti, de, h in related)
               + '</div></div></section>')
    return f"""
<section class="doc-band" id="top">
  <div class="wrap">
    <div class="crumbs">{back_top}{crumb}</div>
    <div class="doc-hero">
      <div class="kicker">{kicker}</div>
      <h1>{title}</h1>
      <p class="sum">{summary}</p>
      {st}
      <div class="meta-row">{meta}</div>
    </div>
  </div>
</section>
<div class="wrap">
  {kp}
  <div class="doc">
    <aside class="toc-wrap"><nav class="toc" aria-label="{t('On this page', 'Sur cette page')}"><b>{t('ON THIS PAGE', 'SUR CETTE PAGE')}</b>{toc}</nav>{toc_cta}</aside>
    <div class="doc-body">{secs}{pnh}{back_end}</div>
  </div>
</div>
{rel}
"""

"""Header and footer shared by every page, homepage included. Styles: assets/css/site.css."""
from common import EMAIL, LINKEDIN

SEARCH = '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'


def entete(x, lp_root, other, *, home=False, path=""):
    """lp_root: path to this language's folder ('' or '../'). other: same page in the other language."""
    t = x.t
    ol = t("fr", "en")
    idx = "" if home else lp_root + "index.html"
    items = [("#services" if home else lp_root + "services.html", "Services", path == "services.html"),
             (idx + "#featured", t("Projects", "Projets"), path.startswith("projects/")),
             ("#experience" if home else lp_root + "about.html", t("Experience", "Parcours"), path in ("about.html", "cv.html"))]
    links = "".join(f'<a href="{h}"{" class=on" if on else ""}>{n}</a>' for h, n, on in items)
    search = "" if home else f'<button class="s-ic" id="searchBtn" type="button" aria-label="{t("Search the site", "Rechercher sur le site")}" aria-haspopup="dialog">{SEARCH}</button>'
    return f"""<header class="s-bar"><div class="s-w">
  <a class="s-logo" href="{"#top" if home else idx}"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M7 10h11M12.5 10v13M17 23V13l4.5 5 4.5-5v10" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Tarek Medjoub</a>
  <nav class="s-nav" id="nav" aria-label="{t('Main', 'Principale')}">{links}<a class="s-me" href="{lp_root}contact.html">{t('Contact me', 'Me contacter')}</a></nav>
  {search}<a class="s-lg" href="{other}" data-lang="{ol}" hreflang="{ol}" lang="{ol}" aria-label="{t('Version française', 'English version')}">{ol.upper()}</a>
  <button class="s-mb" id="menuBtn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
</div></header>"""


def pied(x, root, lp_root, *, home=False, call=True):
    """call=False: links only, for pages that are already about getting in touch."""
    t = x.t
    cv = root + t("assets/CV_Tarek_MEDJOUB_EN.pdf", "assets/CV_Tarek_MEDJOUB.pdf")
    big = "" if not call else f"""<h2 class="s-h">{t('Let’s talk about your network', 'Parlons de votre réseau')}</h2>
<div class="s-r"><p>{t('Explain what you need in your own words. I’ll tell you if I can help.', 'Expliquez-moi votre besoin avec vos mots. Je vous dis si je peux aider.')}</p><div><a class="s-btn" href="{lp_root}contact.html">{t('Write to me', 'M’écrire')}</a><a class="s-btn o" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div></div>"""
    links = [(lp_root + "about.html", t("About me", "À propos")), (cv, "CV (PDF)"), (lp_root + "demo.html", t("Failover demo", "Démo de panne")),
             (lp_root + "resources.html", t("Technical guides", "Guides techniques")), (lp_root + "tools.html", t("Network tools", "Outils réseau"))]
    lk = "".join(f'<a href="{h}">{n}</a>' for h, n in links)
    icons = "" if home else f'<a href="https://tabler.io/icons" target="_blank" rel="noopener">{t("Icons: Tabler, Fluent (MIT)", "Icônes : Tabler, Fluent (MIT)")}</a>'
    return f"""<footer class="s-end{"" if call else " s-min"}"{' id="contact"' if home else ""}><div class="s-gl" aria-hidden="true"><div class="s-w"><i></i><i></i><i></i></div></div><div class="s-w">{big}
<div class="s-fo"><span>© <span class="yr">2026</span> Tarek Medjoub, Paris</span><a href="mailto:{EMAIL}">{EMAIL}</a>{lk}{icons}</div></div></footer>"""

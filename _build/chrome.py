"""Site-wide header (utility bar + mega menu) and footer, vendor-site style."""
from common import EMAIL, LINKEDIN

# Duotone icons: a soft filled shape (d1) + a stroke drawn with pathLength=100 (d2), animated in CSS.
ICON = {
    # name: (soft fill elements, stroke path)
    "routing": ('<rect class="d1" x="3" y="9" width="18" height="7" rx="2"/>',
                "M5 9h14a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2zM7 12.5h.01M10 12.5h.01M14 7V3M12 5l2-2 2 2M10 18v3M8 19l2 2 2-2"),
    "security": ('<path class="d1" d="M12 3l7 2.6v5.6c0 4.6-3 7.6-7 8.8-4-1.2-7-4.2-7-8.8V5.6z"/>',
                 "M12 3l7 2.6v5.6c0 4.6-3 7.6-7 8.8-4-1.2-7-4.2-7-8.8V5.6zM9 11.5l2.2 2.2L15.5 9.5"),
    "sdwan": ('<circle class="d1" cx="14" cy="12" r="4"/>',
              "M14 8a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM4 5a1.6 1.6 0 1 0 .01 0M4 19a1.6 1.6 0 1 0 .01 0M5.3 6.2l5.5 3.6M5.3 17.8l5.5-3.6M18 12h3"),
    "cloud": ('<path class="d1" d="M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 9a4.5 4.5 0 0 0 1 9z"/>',
              "M7 18h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 9a4.5 4.5 0 0 0 1 9zM12 15v-5M9.5 12.5L12 10l2.5 2.5"),
    "ops": ('<path class="d1" d="M4 20V15l4-4 3 3 5-6 4 3v9z"/>',
            "M3 3v18h18M7 15l4-4 3 3 5-6M19 8h.01"),
    "case": ('<rect class="d1" x="3" y="7" width="18" height="12" rx="2"/>',
             "M5 7h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2zM9 7V5h6v2M3 12h18"),
    "lab": ('<path class="d1" d="M6.5 15h11l1.8 3.2A2 2 0 0 1 17.6 21H6.4a2 2 0 0 1-1.7-2.8z"/>',
            "M9 3v6l-5 9a2 2 0 0 0 1.8 3h12.4a2 2 0 0 0 1.8-3l-5-9V3M8 3h8M6.5 15h11"),
    "tool": ('<circle class="d1" cx="17" cy="7" r="4"/>',
             "M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"),
    "user": ('<circle class="d1" cx="12" cy="8" r="4"/>', "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0"),
    "mail": ('<rect class="d1" x="3" y="5" width="18" height="14" rx="2"/>', "M5 5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zM3 7l9 6 9-6"),
    "arrow": ("", "M5 12h14M13 6l6 6-6 6"),
    # toolkit
    "subnet": ('<rect class="d1" x="3" y="3" width="8" height="8" rx="1.5"/>',
               "M4.5 3h15A1.5 1.5 0 0 1 21 4.5v15a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19.5v-15A1.5 1.5 0 0 1 4.5 3zM3 11h18M11 3v18M16 11v10"),
    "ipv6": ('<circle class="d1" cx="12" cy="12" r="9"/>',
             "M12 3a9 9 0 1 1 0 18 9 9 0 0 1 0-18zM3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"),
    "vlsm": ('<rect class="d1" x="3" y="3" width="18" height="9" rx="1.5"/>',
             "M4.5 3h15A1.5 1.5 0 0 1 21 4.5v15a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19.5v-15A1.5 1.5 0 0 1 4.5 3zM3 12h18M12 12v9M16.5 12v9"),
    "wildcard": ('<path class="d1" d="M12 3l7 2.6v5.6c0 4.6-3 7.6-7 8.8-4-1.2-7-4.2-7-8.8V5.6z"/>',
                 "M12 3l7 2.6v5.6c0 4.6-3 7.6-7 8.8-4-1.2-7-4.2-7-8.8V5.6zM9 10h6M9 13.5h4"),
    "mss": ('<rect class="d1" x="2" y="8" width="20" height="8" rx="4"/>',
            "M6 8h12a4 4 0 0 1 0 8H6a4 4 0 0 1 0-8zM7 12h10M14 10l2 2-2 2"),
}



# Tabler Icons (MIT) — https://github.com/tabler/tabler-icons
TABLER = {
"routing": "<path d=\"M3 15a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2l0 -4\"/><path d=\"M17 17l0 .01\"/><path d=\"M13 17l0 .01\"/><path d=\"M15 13l0 -2\"/><path d=\"M11.75 8.75a4 4 0 0 1 6.5 0\"/><path d=\"M8.5 6.5a8 8 0 0 1 13 0\"/>",
"security": "<path d=\"M12 3a12 12 0 0 0 8.5 3a12 12 0 0 1 -8.5 15a12 12 0 0 1 -8.5 -15a12 12 0 0 0 8.5 -3\"/><path d=\"M11 11a1 1 0 1 0 2 0a1 1 0 1 0 -2 0\"/><path d=\"M12 12l0 2.5\"/>",
"sdwan": "<path d=\"M21 17h-5.397a5 5 0 0 1 -4.096 -2.133l-.514 -.734a5 5 0 0 0 -4.096 -2.133h-3.897\"/><path d=\"M21 7h-5.395a5 5 0 0 0 -4.098 2.135l-.51 .73a5 5 0 0 1 -4.097 2.135h-3.9\"/><path d=\"M18 10l3 -3l-3 -3\"/><path d=\"M18 20l3 -3l-3 -3\"/>",
"cloud": "<path d=\"M3 20h7\"/><path d=\"M14 20h7\"/><path d=\"M10 20a2 2 0 1 0 4 0a2 2 0 0 0 -4 0\"/><path d=\"M12 16v2\"/><path d=\"M8 16.004h-1.343c-2.572 -.004 -4.657 -2.011 -4.657 -4.487c0 -2.475 2.085 -4.482 4.657 -4.482c.393 -1.762 1.794 -3.2 3.675 -3.773c1.88 -.572 3.956 -.193 5.444 1c1.488 1.19 2.162 3.007 1.77 4.769h.99c1.913 0 3.464 1.56 3.464 3.486c0 1.927 -1.551 3.487 -3.465 3.487h-2.535\"/>",
"ops": "<path d=\"M3 12h4.5l1.5 -6l4 12l2 -9l1.5 3h4.5\"/>",
"auto": "<path d=\"M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065\"/><path d=\"M10 9v6l5 -3l-5 -3\"/>",
"arch": "<path d=\"M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2\"/><path d=\"M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2\"/><path d=\"M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2\"/><path d=\"M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1\"/><path d=\"M12 9l0 3\"/>",
"vlab": "<path d=\"M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2\"/><path d=\"M12 20h-6a3 3 0 0 1 -3 -3v-2a3 3 0 0 1 3 -3h10.5\"/><path d=\"M16 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0\"/><path d=\"M18 14.5v1.5\"/><path d=\"M18 20v1.5\"/><path d=\"M21.032 16.25l-1.299 .75\"/><path d=\"M16.27 19l-1.3 .75\"/><path d=\"M14.97 16.25l1.3 .75\"/><path d=\"M19.733 19l1.3 .75\"/><path d=\"M7 8v.01\"/><path d=\"M7 16v.01\"/>",
"case": "<path d=\"M14 3v4a1 1 0 0 0 1 1h4\"/><path d=\"M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2\"/><path d=\"M9 17h6\"/><path d=\"M9 13h6\"/>",
"lab": "<path d=\"M9 3l6 0\"/><path d=\"M10 9l4 0\"/><path d=\"M10 3v6l-4 11a.7 .7 0 0 0 .5 1h11a.7 .7 0 0 0 .5 -1l-4 -11v-6\"/>",
"tool": "<path d=\"M7 10h3v-3l-3.5 -3.5a6 6 0 0 1 8 8l6 6a2 2 0 0 1 -3 3l-6 -6a6 6 0 0 1 -8 -8l3.5 3.5\"/>",
"user": "<path d=\"M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0\"/><path d=\"M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2\"/>",
"mail": "<path d=\"M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10\"/><path d=\"M3 7l9 6l9 -6\"/>",
"arrow": "<path d=\"M5 12l14 0\"/><path d=\"M13 18l6 -6\"/><path d=\"M13 6l6 6\"/>",
"network": "<path d=\"M10 19a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M18 5a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M10 5a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M6 12a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M18 19a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M14 12a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M22 12a2 2 0 1 0 -4 0a2 2 0 0 0 4 0\"/><path d=\"M6 12h4\"/><path d=\"M14 12h4\"/><path d=\"M15 7l-2 3\"/><path d=\"M9 7l2 3\"/><path d=\"M11 14l-2 3\"/><path d=\"M13 14l2 3\"/>",
"route": "<path d=\"M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0\"/><path d=\"M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4\"/><path d=\"M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5\"/>"
}


def ico(name, size=18):
    if name in TABLER:
        return (f'<svg class="ti" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{TABLER[name]}</svg>')

    soft, stroke = ICON[name]
    return (f'<svg class="ico-d" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{soft}<path class="d2" pathLength="100" d="{stroke}"/></svg>')


EXPERTISE = [
    ("routing", ("Routing &amp; Switching", "Routage &amp; Commutation"), ("Campus &amp; multisite, OSPF/BGP, HA", "Campus &amp; multisite, OSPF/BGP, HA")),
    ("security", ("Network Security", "Sécurité réseau"), ("FortiGate, segmentation, IPS", "FortiGate, segmentation, IPS")),
    ("sdwan", ("SD-WAN &amp; VPN", "SD-WAN &amp; VPN"), ("SLA steering, IPsec, dual ISP", "Orientation SLA, IPsec, double FAI")),
    ("cloud", ("Hybrid Cloud", "Cloud hybride"), ("Azure, AWS, BGP over IPsec", "Azure, AWS, BGP sur IPsec")),
    ("ops", ("Monitoring &amp; Automation", "Supervision &amp; Automatisation"), ("Zabbix, PRTG, GLPI, Ansible", "Zabbix, PRTG, GLPI, Ansible")),
]


def header(x, root, lp, home):
    from projects_data import PROJECTS
    from labs_data import LABS
    t = x.t
    H = "" if home else root + lp + "index.html"

    def panel(pid, label, cols, feature):
        return f"""
      <li class="mm">
        <button class="mm-btn" type="button" aria-expanded="false" aria-controls="mm-{pid}">{label}<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>
        <div class="mm-panel" id="mm-{pid}">
          <div class="wrap mm-grid">
            {cols}
            {feature}
          </div>
        </div>
      </li>"""

    exp_items = "".join(
        f'<a class="mm-item" href="{root + lp}about.html#expertise-{k}"><span class="mm-ico">{ico(k)}</span><span><b>{t(*n)}</b><small>{t(*d)}</small></span></a>'
        for k, n, d in EXPERTISE)
    exp = panel("expertise", t("Expertise", "Expertise"),
                f'<div class="mm-col mm-col-2"><span class="mm-h">{t("Domains", "Domaines")}</span><div class="mm-items">{exp_items}</div></div>',
                f'<a class="mm-feature" href="{H}#services"><span class="mm-h">{t("Services", "Services")}</span><b>{t("Audit, firewall review, SD-WAN &amp; cloud assessments", "Audit, revue pare-feu, évaluation SD-WAN &amp; cloud")}</b><span class="mm-cta">{t("See how I can help", "Voir comment je peux aider")} {ico("arrow", 14)}</span></a>')

    work_items = "".join(
        f'<a class="mm-item" href="{root + lp}projects/{p["id"]}.html"><span class="mm-ico">{ico("case")}</span><span><b>{t(*p["title"])}</b><small>{p["tagline"]}</small></span></a>'
        for p in PROJECTS)
    work = panel("work", t("Projects", "Projets"),
                 f'<div class="mm-col mm-col-2"><span class="mm-h">{t("Featured work", "Réalisations")}</span><div class="mm-items">{work_items}</div></div>',
                 f'<a class="mm-feature dark" href="{root + lp}projects/sdwan.html"><span class="mm-h">{t("Spotlight", "À la une")}</span><b>{t("From 3–5 minutes to ≈1.5 s failover", "De 3–5 minutes à ≈1,5 s de bascule")}</b><small>{t("Four-site Fortinet SD-WAN migration", "Migration SD-WAN Fortinet sur quatre sites")}</small><span class="mm-cta">{t("Read the case study", "Lire l’étude de cas")} {ico("arrow", 14)}</span></a>')

    lab_items = "".join(
        f'<a class="mm-link" href="{root + lp}labs/{l["id"]}.html"><span>{i + 1:02d}</span>{t(*l["title"])}</a>' for i, l in enumerate(LABS))
    labs = panel("labs", "Labs",
                 f'<div class="mm-col mm-col-2"><span class="mm-h">{t("EVE-NG lab guides", "Guides de lab EVE-NG")}</span><div class="mm-links">{lab_items}</div></div>',
                 f'<a class="mm-feature" href="{root + lp}resources.html"><span class="mm-h">{t("Resource center", "Centre de ressources")}</span><b>{t("Browse every guide, case study and tool in one place", "Tous les guides, études de cas et outils au même endroit")}</b><span class="mm-cta">{t("Open the resource center", "Ouvrir le centre de ressources")} {ico("arrow", 14)}</span></a>')

    tools = [("subnet", t("IPv4 subnet calculator", "Calcul de sous-réseau IPv4")), ("ipv6", t("IPv6 calculator", "Calcul IPv6")),
             ("vlsm", t("VLSM planner", "Planificateur VLSM")), ("wildcard", t("Wildcard &amp; ACL helper", "Assistant wildcard &amp; ACL")), ("mss", "IPsec MTU / MSS")]
    tool_items = "".join(f'<a class="mm-link" href="{root + lp}tools.html#{k}"><span>{ico("tool", 14)}</span>{n}</a>' for k, n in tools)
    toolkit = panel("toolkit", t("Toolkit", "Outils"),
                    f'<div class="mm-col"><span class="mm-h">{t("Free network tools", "Outils réseau gratuits")}</span><div class="mm-links one">{tool_items}</div></div>',
                    f'<a class="mm-feature" href="{root + lp}tools.html"><span class="mm-h">{t("Runs in your browser", "Dans votre navigateur")}</span><b>{t("Subnetting, VLSM and IPsec maths, done in seconds", "Sous-réseaux, VLSM et calculs IPsec en quelques secondes")}</b><span class="mm-cta">{t("Open the toolkit", "Ouvrir les outils")} {ico("arrow", 14)}</span></a>')

    about_items = "".join(f'<a class="mm-link" href="{h}"><span>{ico(i, 14)}</span>{n}</a>' for h, i, n in [
        (f"{root + lp}about.html", "user", t("About me", "À propos")), (f"{root + lp}about.html#experience", "case", t("Experience", "Expérience")),
        (f"{root + lp}about.html#certs", "lab", t("Certifications &amp; education", "Certifications &amp; formation")), (f"{root + lp}cv.html", "case", t("Web CV", "CV web")),
        (f"{root + lp}services.html", "routing", t("Consulting services", "Services de conseil")), (f"{root + lp}contact.html", "mail", "Contact")])
    about = panel("about", t("About", "À propos"),
                  f'<div class="mm-col"><span class="mm-h">Tarek Medjoub</span><div class="mm-links one">{about_items}</div></div>',
                  f'<div class="mm-feature plain"><span class="mm-h">{t("In short", "En bref")}</span><b>{t("Former team leader of six, MBA in project management, based in Paris.", "Ancien chef d’une équipe de six, MBA en management de projet, basé à Paris.")}</b><span class="mm-cta"><a href="{root}{"assets/CV_Tarek_MEDJOUB.pdf" if lp else "assets/CV_Tarek_MEDJOUB_EN.pdf"}" download>{t("Download CV (PDF)", "Télécharger le CV (PDF)")} {ico("arrow", 14)}</a></span></div>')

    res_links = lab_items
    res = panel("resources", t("Resources", "Ressources"),
                f'<div class="mm-col mm-col-2"><span class="mm-h">{t("EVE-NG lab guides", "Guides de lab EVE-NG")}</span><div class="mm-links">{res_links}</div></div>'
                f'<div class="mm-col"><span class="mm-h">{t("Tools &amp; demo", "Outils &amp; démo")}</span><div class="mm-links one">{tool_items}<a class="mm-link" href="{root + lp}demo.html"><span>{ico("sdwan", 14)}</span>{t("Interactive SD-WAN demo", "Démo SD-WAN interactive")}</a></div></div>',
                f'<a class="mm-feature" href="{root + lp}resources.html"><span class="mm-h">{t("Resource center", "Centre de ressources")}</span><b>{t("Every guide, case study and tool in one place", "Tous les guides, études de cas et outils au même endroit")}</b><span class="mm-cta">{t("Open the resource center", "Ouvrir le centre de ressources")} {ico("arrow", 14)}</span></a>')
    cv_pdf = f'{root}{"assets/CV_Tarek_MEDJOUB.pdf" if lp else "assets/CV_Tarek_MEDJOUB_EN.pdf"}'
    cv = f'<li class="mm"><a class="mm-btn mm-cv" href="{cv_pdf}" download>CV<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6"/></svg></a></li>'
    return about + work + exp + res + cv


def utility_bar(x, en_href, fr_href, lang):
    t = x.t
    return f"""<div class="util">
  <div class="wrap">
    <span class="util-status"><span class="dot-ok"></span>{t('Available for opportunities · Île-de-France', 'Disponible · Île-de-France')}</span>
    <span class="util-links">
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      <span class="lang" role="group" aria-label="{t('Language', 'Langue')}">
        <a href="{en_href}" data-lang="en" hreflang="en"{' class="on" aria-current="true"' if lang == 'en' else ''}>EN</a>
        <a href="{fr_href}" data-lang="fr" hreflang="fr"{' class="on" aria-current="true"' if lang == 'fr' else ''}>FR</a>
      </span>
    </span>
  </div>
</div>"""


def footer(x, root, lp, home):
    from projects_data import PROJECTS
    from labs_data import LABS
    t = x.t
    H = "" if home else root + lp + "index.html"
    col = lambda title, links: f'<div class="fcol"><h4>{title}</h4>' + "".join(f'<a href="{h}">{n}</a>' for h, n in links) + "</div>"
    return f"""<footer class="fat">
  <div class="wrap">
    <div class="f-top">
      <div class="f-brand">
        <a href="{root + lp}index.html" class="brand"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 32 32" width="100%" height="100%" aria-hidden="true"><path d="M7 10h11M12.5 10v13M17 23V13l4.5 5 4.5-5v10" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="7" cy="10" r="2.1" fill="currentColor"/><circle cx="12.5" cy="23" r="2.1" fill="currentColor"/><circle cx="21.5" cy="18" r="2.1" fill="#38bdf8"/><circle cx="26" cy="23" r="2.1" fill="currentColor"/></svg></span><span class="brand-txt">Tarek Medjoub<small>{t('Network · Security · Cloud', 'Réseaux · Sécurité · Cloud')}</small></span></a>
        <p>{t('I design, secure and monitor multisite enterprise networks, from campus to cloud.', 'Je conçois, sécurise et supervise des réseaux d’entreprise multisites, du campus au cloud.')}</p>
        <a class="btn primary" href="{root + lp}contact.html">{t('Contact me', 'Me contacter')}</a>
      </div>
      {col(t('Expertise', 'Expertise'), [(f'{root + lp}about.html#expertise-{k}', t(*n)) for k, n, _ in EXPERTISE])}
      {col(t('Projects', 'Projets'), [(f'{root + lp}projects/{p["id"]}.html', t(*p["title"])) for p in PROJECTS])}
      {col(t('Resources', 'Ressources'), [(f'{root + lp}resources.html', t('Resource center', 'Centre de ressources')), (f'{root + lp}labs/{LABS[0]["id"]}.html', t('Lab guides', 'Guides de lab')), (f'{root + lp}tools.html', t('Network toolkit', 'Outils réseau')), (f'{root + lp}cv.html', t('Web CV', 'CV web'))])}
      {col('Contact', [(f'mailto:{EMAIL}', EMAIL), (LINKEDIN, 'LinkedIn'), (f'{root + lp}contact.html', t('Send a message', 'Envoyer un message'))])}
    </div>
    <div class="f-bottom">
      <span>© <span class="yr">2026</span> Tarek Medjoub · Paris, France</span>
      <span>{t('Built and maintained by me · hosted on GitHub Pages', 'Conçu et maintenu par moi · hébergé sur GitHub Pages')} · <a href="https://tabler.io/icons" target="_blank" rel="noopener">{t('Icons: Tabler (MIT)', 'Icônes : Tabler (MIT)')}</a></span>
    </div>
  </div>
</footer>"""

"""Homepage projects: five colour panels side by side, one open at a time. Each open panel plays a small scene.
Styles: .px / .pz in assets/css/accueil.css. Texts: t('English', 'Français')."""
import random

HOUSE = '<path d="M{x} {y}v-34l20-15 20 15v34z" fill="{c}"/>'


def house(cx, base, c):
    return HOUSE.format(x=cx - 20, y=base, c=c)


def scene_sdwan():
    top, bot = "M150 160C240 40 424 40 514 160", "M150 160C240 280 424 280 514 160"
    return f"""<g fill="none" stroke-linecap="round" stroke-width="16"><path class="a-top" d="{top}" stroke="#ff6f61" stroke-dasharray="1 30"/><path class="a-ok" d="{top}" stroke="#8fd8ff"/><path class="a-bot" d="{bot}" stroke="#1fc98b"/>
<path class="a-ok mv" d="{top}" stroke="#fff" stroke-width="7" stroke-dasharray="1 39"/><path class="a-flow mv" d="{bot}" stroke="#fff" stroke-width="7" stroke-dasharray="1 39"/></g>
<g class="a-cut"><circle cx="332" cy="70" r="27" fill="#fff"/><path d="M322 60l20 20M342 60l-20 20" stroke="#ff6f61" stroke-width="8" stroke-linecap="round"/></g>
<rect x="78" y="104" width="112" height="112" rx="28" fill="#fff"/>{house(134, 186, "#0a3fd4")}
<rect x="474" y="104" width="112" height="112" rx="28" fill="#fff"/><path d="M506 190v-64h48v64z" fill="#0a3fd4"/><path d="M520 142h6M534 142h6M520 160h6M534 160h6" stroke="#fff" stroke-width="7"/>"""


def scene_alerts():
    out = ""
    for i, (c, w) in enumerate((("#ff6f61", 190), ("#ffb800", 140), ("#ff6f61", 170))):
        y = 44 + i * 82
        out += f"""<g class="a-mail" style="--d:{i * .5}s"><rect x="70" y="{y}" width="92" height="64" rx="14" fill="#fff"/><path d="M82 {y + 15}l34 24 34-24" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
<path class="a-mail" style="--d:{i * .5 + .15}s" d="M186 {y + 32}h40M212 {y + 18}l15 14-15 14" fill="none" stroke="#0a7a53" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<g class="a-tick" style="--d:{i * .5 + .5}s"><rect x="256" y="{y}" width="338" height="64" rx="18" fill="#0a7a53"/><circle cx="292" cy="{y + 32}" r="17" fill="#fff"/><path d="M284 {y + 32}l6 6 11-12" fill="none" stroke="#0a7a53" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M330 {y + 32}h{w}" stroke="#6fd0ad" stroke-width="13" stroke-linecap="round"/></g>"""
    return out


def scene_cloud():
    cloud = '<path d="M{0} 128a36 36 0 0 1 2-72 50 50 0 0 1 93-5 38 38 0 0 1 2 77z" fill="#fff"/><text x="{1}" y="107" text-anchor="middle" font-size="25" font-weight="800" fill="{3}">{2}</text>'
    l, r = "M296 236C200 236 160 210 160 146", "M368 236C464 236 504 210 504 146"
    return f"""<g fill="none" stroke-linecap="round" stroke-width="16"><path d="{l}" stroke="#0a3fd4"/><path d="{r}" stroke="#0a7a53"/><path class="mv" d="{l}M{r[1:]}" stroke="#fff" stroke-width="7" stroke-dasharray="1 39"/></g>
{cloud.format(110, 160, "Azure", "#0a3fd4")}{cloud.format(454, 504, "AWS", "#0a7a53")}
<rect x="276" y="180" width="112" height="112" rx="28" fill="#0a1c4a"/>{house(332, 262, "#fff")}"""


def scene_shared():
    a, b = "M92 78C190 78 170 142 270 142H394C494 142 474 78 572 78", "M92 242C190 242 170 178 270 178H394C494 178 474 242 572 242"
    ends = "".join(f'<rect x="{x}" y="{y - 40}" width="80" height="80" rx="22" fill="{c}"/>{house(x + 40, y + 24, "#0a1c4a")}' for x in (40, 544) for y, c in ((78, "#8fd8ff"), (242, "#1fc98b")))
    return f"""<rect x="226" y="104" width="212" height="112" rx="56" fill="#1f3c86"/><g fill="none" stroke-linecap="round" stroke-width="15"><path d="{a}" stroke="#8fd8ff"/><path d="{b}" stroke="#1fc98b"/><path class="mv" d="{a}{b}" stroke="#0a1c4a" stroke-width="6" stroke-dasharray="1 39"/></g>{ends}"""


def scene_zones():
    rnd = random.Random(7)
    cols = ["#0a3fd4", "#1fc98b", "#ff6f61", "#ffb800"]
    boxes = dots = ""
    for i in range(12):
        bx, by, c = 62 + (i % 6) * 92, 40 + (i // 6) * 126, cols[(i + i // 6) % 4]
        boxes += f'<rect class="a-box" x="{bx}" y="{by}" width="80" height="112" rx="20" fill="#fff"/>'
        for k in range(6):
            x, y = bx + 25 + (k % 2) * 30, by + 26 + (k // 2) * 30
            dots += f'<circle class="a-dot" cx="{x}" cy="{y}" r="10" fill="{c}" style="--x:{rnd.randint(50, 614) - x}px;--y:{rnd.randint(30, 290) - y}px"/>'
    return boxes + dots


ICONS = {
    "sdwan": '<path d="M8 28C16 6 40 6 48 28M8 28C16 50 40 50 48 28" fill="none" stroke="currentColor" stroke-width="5"/><circle cx="8" cy="28" r="7" fill="currentColor"/><circle cx="48" cy="28" r="7" fill="currentColor"/>',
    "alerts": '<path d="M12 40h32c-4-5-4-9-4-16a12 12 0 0 0-24 0c0 7 0 11-4 16zM24 47h8" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    "cloud": '<path d="M16 42a10 10 0 0 1 0-20 14 14 0 0 1 26-1 10.500 10.500 0 0 1 0 21z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>',
    "shared": '<path d="M6 14c14 0 10 9 22 9s8-9 22-9M6 42c14 0 10-9 22-9s8 9 22 9" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>',
    "zones": '<g fill="currentColor"><rect x="7" y="7" width="18" height="18" rx="5"/><rect x="31" y="7" width="18" height="18" rx="5"/><rect x="7" y="31" width="18" height="18" rx="5"/><rect x="31" y="31" width="18" height="18" rx="5"/></g>',
}


def projets(t):
    P = [
        ("sdwan", "sdwan", scene_sdwan, t("Backup link", "Secours"), t("Sites that stay connected", "Des sites qui restent connectés"),
         t("I led the move of a multisite industrial network to a system that switches connections on its own.", "J’ai piloté le passage d’un réseau industriel de plusieurs sites à un système qui change de connexion tout seul."),
         t("Company project, Condor Electronics", "Projet en entreprise, Condor Electronics"), t("1.5 s", "1,5 s"), t("offline in the lab, down from 3 to 5 minutes", "de coupure en laboratoire, contre 3 à 5 minutes avant")),
        ("alerts", "monitoring-stack", scene_alerts, t("Alerts", "Alertes"), t("No more forgotten alerts", "Plus aucune alerte oubliée"),
         t("Alerts arrived by email and nobody followed them up. Each one is now tracked to the end.", "Les alertes arrivaient par e-mail et personne ne les suivait. Chacune est maintenant suivie jusqu’au bout."),
         t("Operations, Condor Electronics", "Exploitation, Condor Electronics"), "1 ticket", t("opened automatically for each alert", "ouvert tout seul pour chaque alerte")),
        ("cloud", "hybrid-cloud", scene_cloud, "Cloud", t("One office connected to two clouds", "Un bureau relié à deux clouds"),
         t("The same site reaches Azure and AWS over encrypted links.", "Le même site communique avec Azure et AWS par des liaisons chiffrées."),
         t("Built in the lab", "Réalisé en laboratoire"), "2 clouds", t("connected, and kept separate", "reliés, sans se mélanger")),
        ("shared", "mpls-l3vpn", scene_shared, t("Sharing", "Partage"), t("Two clients, one network", "Deux clients, un seul réseau"),
         t("Two companies share the same infrastructure without ever seeing each other.", "Deux entreprises partagent la même infrastructure sans jamais se voir."),
         t("Designed and tested in the lab", "Conçu et testé en laboratoire"), t("2 clients", "2 clients"), t("fully separated from each other", "totalement séparés l’un de l’autre")),
        ("zones", "lan-optimization", scene_zones, "Zones", t("A large network put back in order", "Un grand réseau remis en ordre"),
         t("Over 800 devices were mixed together. Each one now has its place, by role.", "Plus de 800 appareils étaient mélangés. Chacun a maintenant sa place, selon son rôle."),
         t("Design, validated in the lab", "Conception, validée en laboratoire"), "12 zones", t("separated from each other", "séparées les unes des autres")),
    ]
    out = ""
    for n, (k, page, scene, short, title, text, origin, big, cap) in enumerate(P):
        on = n == 0
        out += f"""
  <article class="pz z-{k}{' on' if on else ''}">
    <h3 class="pz-h"><button type="button" class="pz-b" id="pzb-{k}" aria-expanded="{'true' if on else 'false'}" aria-controls="pz-{k}"><svg viewBox="0 0 56 56" aria-hidden="true">{ICONS[k]}</svg><span>{short}</span></button></h3>
    <div class="pz-w" id="pz-{k}" role="region" aria-labelledby="pzb-{k}"><div class="pz-c">
      <svg class="pz-s" viewBox="30 20 604 290" preserveAspectRatio="xMidYMid meet" aria-hidden="true">{scene()}</svg>
      <div class="pz-t"><div><h4>{title}</h4><p>{text}</p><small>{origin}</small></div>
      <div class="pz-n"><strong>{big}</strong><span>{cap}</span><a class="pill" href="projects/{page}.html" aria-label="{t('See the project:', 'Voir le projet :')} {title}">{t('See the project', 'Voir le projet')}</a></div></div>
    </div></div>
  </article>"""
    return f"""<section id="featured"><div class="w"><div class="ph"><h2 class="tt">{t('What I have done', 'Ce que j’ai déjà fait')}</h2><p>{t('Five projects. Pick a colour to open one.', 'Cinq projets. Choisissez une couleur pour en ouvrir un.')}</p></div>
<div class="px" id="px">{out}
</div></div></section>"""

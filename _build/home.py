"""Homepage, enterprise-vendor style: hero band, services tiles, expertise explorer,
featured work, live demo band, journey, resource center, credentials, CTA, contact."""
import re
from common import VER, L, layout, EMAIL, LINKEDIN, SITE
from labs_data import LABS
from projects_data import PROJECTS
from chrome import ico, cico, EXPERTISE


def home(lang, page="index"):
    x = L(lang); t = x.t
    root = "../" if lang == "fr" else ""
    cv_en = root + "assets/CV_Tarek_MEDJOUB_EN.pdf"
    cv_fr = root + "assets/CV_Tarek_MEDJOUB.pdf"
    cv_main = cv_fr if lang == "fr" else cv_en
    P = {p["id"]: p for p in PROJECTS}
    LB = {l["id"]: l for l in LABS}

    def chips(items, hl=()):
        return '<div class="chips">' + "".join(f'<span class="chip{" hl" if c in hl else ""}">{c}</span>' for c in items) + "</div>"

    # ───────── illustrations (inline SVG, theme-aware) ─────────
    ILL = {
        "audit": '<svg viewBox="0 0 320 160" aria-hidden="true"><rect x="40" y="26" width="150" height="108" rx="10" class="il-card"/><path d="M60 54h90M60 74h110M60 94h70M60 114h96" class="il-line"/><circle cx="222" cy="88" r="36" class="il-ring"/><path d="M248 114l26 26" class="il-strong"/><path d="M206 88l11 11 22-24" class="il-ok"/></svg>',
        "firewall": '<svg viewBox="0 0 320 160" aria-hidden="true"><path d="M160 22l62 22v42c0 34-26 52-62 60-36-8-62-26-62-60V44z" class="il-card"/><path d="M160 46l38 14v26c0 22-16 34-38 40" class="il-strong"/><path d="M30 80h50M240 80h50" class="il-line"/><circle cx="30" cy="80" r="6" class="il-dot"/><circle cx="290" cy="80" r="6" class="il-dot"/><path d="M84 72l10 8-10 8" class="il-x"/></svg>',
        "sdwan": '<svg viewBox="0 0 320 160" aria-hidden="true"><circle cx="160" cy="80" r="22" class="il-ring"/><g class="il-line"><path d="M60 34L142 70M60 126L142 90M260 34L178 70M260 126L178 90"/></g><g class="il-dash"><path d="M66 46L144 78M66 114L144 82M254 46L176 78M254 114L176 82"/></g><g class="il-card"><rect x="30" y="20" width="44" height="28" rx="6"/><rect x="30" y="112" width="44" height="28" rx="6"/><rect x="246" y="20" width="44" height="28" rx="6"/><rect x="246" y="112" width="44" height="28" rx="6"/></g><circle cx="104" cy="52" r="5" class="il-dot"/><circle cx="214" cy="106" r="5" class="il-dot"/></svg>',
        "cloud": '<svg viewBox="0 0 320 160" aria-hidden="true"><path d="M206 76a30 30 0 0 0-58-8 24 24 0 0 0-4 47h60a20 20 0 0 0 2-39z" class="il-card"/><rect x="40" y="96" width="70" height="40" rx="8" class="il-card"/><path d="M110 112C140 112 140 100 150 100" class="il-dash"/><path d="M58 112h34M58 122h22" class="il-line"/><path d="M230 50l40-22M230 110l40 22" class="il-line"/><circle cx="274" cy="26" r="9" class="il-ring"/><circle cx="274" cy="134" r="9" class="il-ring"/></svg>',
    }

    # ───────── 1. hero (bold blue, grid lines) ─────────


    def health():
        ok = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
        rows = [("WAN · SD-WAN", t('3 branches · 6 members', '3 agences · 6 membres'), t('SLA met', 'SLA OK'), "28 ms"),
                ("MPLS core", t('LDP 4/4 · VPNv4 via RR', 'LDP 4/4 · VPNv4 via RR'), t('Oper', 'Oper'), "2 VRF"),
                ("FortiGate HA", t('Active-passive · 2 heartbeats', 'Actif-passif · 2 heartbeats'), t('In sync', 'Synchro'), "FGCP"),
                ("Cloud · BGP", "Azure VPN GW · AWS TGW", t('3/3 up', '3/3 actifs'), "IKEv2"),
                ("Campus LAN", t('HSRP · 12 VLANs', 'HSRP · 12 VLAN'), t('Active', 'Actif'), "&lt;1 s")]
        trs = ''.join(f'<div class="nh-r"><span class="nh-d"><b>{a}</b><small>{b}</small></span><span class="nh-m">{d}</span><span class="dh-sla ok">{ok}{c}</span></div>' for a, b, c, d in rows)
        return f"""<div class="dh nh" aria-hidden="true">
  <div class="dh-top"><span class="dh-t"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg>{t('Network health', 'Santé du réseau')}</span><span class="dh-pill ok"><i></i>{t('All services up', 'Tous les services actifs')}</span></div>
  {trs}
  <div class="dh-foot"><span><i class="g"></i>Zabbix · {t('0 open P1', '0 P1 ouvert')}</span><span><i class="g"></i>GLPI · {t('auto-ticketing on', 'tickets auto actifs')}</span></div>
</div>"""

    def dash(failed=False):
        ok_ico = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg>'
        rows = [("SITE-A", "FG-100F", 28, 41), ("SITE-B", "FG-100F", 33, 47), ("SITE-C", "FG-60F", 46, 58)]
        trs = ""
        for name, model, l1, l2 in rows:
            if failed:
                p = f'<span class="dh-m down">ISP-1</span><span class="dh-m act">ISP-2</span>'; lat = f'{l2} ms'; sla = f'<span class="dh-sla warn">{t("Steered", "Basculé")}</span>'
            else:
                p = f'<span class="dh-m act">ISP-1</span><span class="dh-m">ISP-2</span>'; lat = f'{l1} ms'; sla = f'<span class="dh-sla ok">{ok_ico}{t("Met", "OK")}</span>'
            trs += f'<div class="dh-r"><span class="dh-s"><b>{name}</b><small>{model}</small></span><span class="dh-ms">{p}</span><span class="dh-l">{lat}</span>{sla}</div>'
        line = "M0 44 L20 40 L40 42 L60 38 L80 41 L100 36 L120 39 L140 35 L160 38 L180 34 L200 37 L220 33 L240 36 L260 32 L280 35 L300 31"
        if failed:
            line = "M0 40 L20 38 L40 41 L60 37 L80 39 L100 36 L120 38 L140 37 L150 6 L156 6 L162 30 L180 32 L200 29 L220 31 L240 28 L260 30 L280 27 L300 29"
        status = f'<span class="dh-pill warn">{t("ISP-1 down · traffic on backup", "ISP-1 coupé · trafic sur secours")}</span>' if failed else f'<span class="dh-pill ok"><i></i>{t("All SLAs met", "Toutes les SLA respectées")}</span>'
        return f"""<div class="dh{' failed' if failed else ''}" aria-hidden="true">
  <div class="dh-top"><span class="dh-t"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 14h3M8 17h6"/></svg>{t("SD-WAN overview", "Vue d’ensemble SD-WAN")} · FG-HQ</span>{status}</div>
  <div class="dh-h"><span>{t("Branch", "Agence")}</span><span>{t("Members", "Membres")}</span><span>{t("Latency", "Latence")}</span><span>SLA</span></div>
  {trs}
  <div class="dh-chart"><div class="dh-ch"><span>{t("SLA probe latency · SITE-A", "Latence des sondes SLA · SITE-A")}</span><span class="dh-thr">{t("threshold 100 ms", "seuil 100 ms")}</span></div>
    <svg viewBox="0 0 300 50" preserveAspectRatio="none"><path d="M0 12H300" class="dh-tl"/><path d="{line} L300 50 L0 50Z" class="dh-area"/><path d="{line}" class="dh-ln"/></svg></div>
  <div class="dh-foot"><span><i class="g"></i>Azure VPN GW · BGP Established</span><span><i class="g"></i>AWS TGW · BGP Established</span></div>
</div>"""
    hero_art = """<svg class="bh-svg" viewBox="0 0 520 440" aria-hidden="true">
  <defs><path id="p1" d="M92 84 C170 84 180 200 248 214"/><path id="p2" d="M92 220 H248"/><path id="p3" d="M92 356 C170 356 180 240 248 226"/>
  <path id="p4" d="M292 214 C350 200 360 118 424 112"/><path id="p5" d="M292 226 C350 240 360 322 424 328"/></defs>
  <g class="bh-l"><use href="#p1"/><use href="#p2"/><use href="#p3"/></g>
  <g class="bh-l v"><use href="#p4"/><use href="#p5"/></g>
  <g class="bh-flow"><use href="#p1"/><use href="#p2"/><use href="#p3"/><use href="#p4"/><use href="#p5"/></g>
  <g class="bh-pk"><circle r="4"><animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#p1"/></animateMotion></circle>
  <circle r="4"><animateMotion dur="2.2s" begin=".6s" repeatCount="indefinite"><mpath href="#p2"/></animateMotion></circle>
  <circle r="4"><animateMotion dur="2.9s" begin="1.1s" repeatCount="indefinite"><mpath href="#p3"/></animateMotion></circle>
  <circle r="4" class="c"><animateMotion dur="2.4s" begin=".3s" repeatCount="indefinite"><mpath href="#p4"/></animateMotion></circle>
  <circle r="4" class="c"><animateMotion dur="2.7s" begin="1.4s" repeatCount="indefinite"><mpath href="#p5"/></animateMotion></circle></g>
  <g class="bh-n"><rect x="20" y="64" width="72" height="40" rx="10"/><rect x="20" y="200" width="72" height="40" rx="10"/><rect x="20" y="336" width="72" height="40" rx="10"/></g>
  <g class="bh-t"><text x="56" y="89">SITE-A</text><text x="56" y="225">SITE-B</text><text x="56" y="361">SITE-C</text></g>
  <circle cx="270" cy="220" r="52" class="bh-halo"/><rect x="226" y="192" width="88" height="56" rx="14" class="bh-hub"/>
  <text x="270" y="217" class="bh-ht">HQ HUB</text><text x="270" y="234" class="bh-hs">FortiGate</text>
  <g class="bh-c"><path d="M424 128h52a18 18 0 0 0 2-36 26 26 0 0 0-50-6 18 18 0 0 0-4 42z"/><path d="M424 344h52a18 18 0 0 0 2-36 26 26 0 0 0-50-6 18 18 0 0 0-4 42z"/></g>
  <g class="bh-t"><text x="452" y="150">AZURE</text><text x="452" y="366">AWS</text></g>
  <text x="168" y="160" class="bh-tag">IPsec · BGP</text><text x="350" y="268" class="bh-tag">LAB FAILOVER ≈1.5 s</text>
</svg>"""
    hero = f"""
<section class="bh" id="top">
  <div class="bh-lines" aria-hidden="true"><span></span><span></span><span></span></div>
  <div class="wrap bh-in">
    <div class="bh-copy">
      <span class="bh-avail"><i></i>{t('Available for opportunities in France', 'Disponible pour de nouvelles opportunités en France')}</span>
      <h1 class="bh-name">Tarek Medjoub</h1>
      <p class="bh-role">{t('Network &amp; Security Engineer', 'Ingénieur Réseaux &amp; Sécurité')}<span>{t('Infrastructure Project Lead', 'Chef de projet Infrastructure')}</span></p>
      <p class="bh-lede">{t('I design, secure and operate multisite enterprise networks, from Fortinet SD-WAN migrations to MPLS VPNs and hybrid cloud connectivity. I have led a six-person infrastructure team and run network projects from design to handover.',
                             'J’accompagne les entreprises dans la conception, la sécurisation et l’exploitation de leurs réseaux multisites : SD-WAN Fortinet, VPN MPLS, routage IP et interconnexion cloud. J’ai encadré une équipe infrastructure de six personnes et piloté des projets réseau de la conception à la passation.')}</p>
      <div class="bh-cta">
        <a class="pill" href="#featured">{t('Explore my projects', 'Découvrir mes projets')}</a>
        <a class="pill ghost" href="{cv_main}" download>{t('Download CV', 'Télécharger mon CV')} <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg></a>
      </div>
      <ul class="bh-meta">
        <li><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Paris, France</li>
        <li>{t('English / French', 'Français / Anglais')}</li>
        <li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a></li>
      </ul>
    </div>
    <figure class="bh-art">
      <div class="dh-wrap">{health()}
        <div class="dh-float"><span class="dh-fi"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 3L4 14h7l-1 7 9-11h-7z"/></svg></span><span><small>{t('Validated before production', 'Validé avant la production')}</small><b>{t('10 EVE-NG lab guides', '10 guides de lab EVE-NG')}</b></span></div>
      </div>
      <figcaption><b>{t('Networks that stay up.', 'Des réseaux fiables et sécurisés.')}</b><a href="demo.html">{t('Simulate a network failure', 'Simuler une panne réseau')} {ico('arrow', 15)}</a></figcaption>
    </figure>
  </div>
</section>"""

    # ───────── sticky section nav + technology strip ─────────
    subnav = f"""
<nav class="subnav" aria-label="{t('Page sections', 'Sections de la page')}">
  <div class="wrap">
    <div class="subnav-links">
      <a href="#services">{t('Services', 'Services')}</a><a href="#expertise">{t('Expertise', 'Expertise')}</a><a href="#work">{t('Work', 'Réalisations')}</a><a href="#demo">{t('Live demo', 'Démo')}</a><a href="#about">{t('About', 'À propos')}</a><a href="#resources">{t('Resources', 'Ressources')}</a><a href="#certs">{t('Credentials', 'Certifications')}</a>
    </div>
  </div>
  <span class="subnav-prog" aria-hidden="true"></span>
</nav>"""
    TECH = ["Fortinet FortiGate", "FortiManager", "FortiAnalyzer", "Fortinet SD-WAN", "Cisco IOS / IOS-XE", "Huawei", "Ubiquiti", "Microsoft Azure", "AWS", "Aviatrix",
            "Zabbix", "PRTG", "GLPI", "ManageEngine OpManager", "EVE-NG", "Ansible", "Windows Server", "Linux", "Wireshark"]
    row = "".join(f"<li>{x}</li>" for x in TECH)
    marquee = f"""
<section class="tech-strip" aria-label="{t('Technologies I work with', 'Technologies utilisées')}">
  <div class="wrap tech-inner">
    <span class="tech-h">{t('Technologies I work with', 'Technologies que j’utilise')}</span>
    <div class="marquee"><ul class="mq-track">{row}</ul><ul class="mq-track" aria-hidden="true">{row}</ul></div>
  </div>
</section>"""

    # ───────── 2. services tiles ─────────
    svc = [("audit", "routing", t('Network &amp; security audit', 'Audit réseau &amp; sécurité'),
            t('Switching, routing and firewall configurations reviewed against best practice, with prioritised findings.', 'Revue des configurations de commutation, routage et pare-feu face aux bonnes pratiques, avec constats priorisés.')),
           ("firewall", "security", t('Firewall policy review', 'Revue des politiques de pare-feu'),
            t('FortiGate rule bases, zones and DMZ, IPS profiles and hardening. Tighter policy, less exposure.', 'Règles FortiGate, zones et DMZ, profils IPS et durcissement. Moins de règles larges, moins d’exposition.')),
           ("sdwan", "sdwan", t('VPN &amp; SD-WAN assessment', 'Évaluation VPN &amp; SD-WAN'),
            t('IPsec and SSL VPN architecture, SD-WAN SLA rules, path steering and dual-ISP failover design.', 'Architecture VPN IPsec et SSL, règles SLA SD-WAN, orientation du trafic et bascule double opérateur.')),
           ("cloud", "cloud", t('Cloud connectivity review', 'Revue de la connectivité cloud'),
            t('Site-to-cloud VPN to Azure and AWS, BGP route propagation, filtering and monitoring.', 'VPN site-à-cloud vers Azure et AWS, propagation BGP, filtrage et supervision.'))]
    tiles = "".join(f"""
      <a class="tile reveal" href="about.html#expertise-{exp}">
        <div class="tile-art">{ILL[il]}</div>
        <div class="tile-body"><h3>{ti}</h3><p>{de}</p><span class="link-arrow">{t('Learn more', 'En savoir plus')} {ico('arrow', 15)}</span></div>
      </a>""" for il, exp, ti, de in svc)
    services = f"""
<section class="band" id="services">
  <div class="wrap">
    <div class="band-head reveal">
      <div><span class="kicker">{t('Services', 'Services')}</span><h2>{t('How I can help your infrastructure', 'Comment je peux aider votre infrastructure')}</h2></div>
      <p>{t('As an independent Network &amp; Security Engineer, I audit and strengthen existing networks. Every engagement ends with clear, usable documentation.', 'Ingénieur réseaux &amp; sécurité indépendant, j’audite et je renforce les réseaux existants. Chaque mission se termine par une documentation claire et exploitable.')}</p>
    </div>
    <div class="tiles">{tiles}
    </div>
  </div>
</section>"""

    PROCESS = f'''<div class="proc-wrap reveal"><span class="kicker">{t("How I work", "Ma méthode")}</span><ol class="process" aria-label="{t('Working method', 'Méthode de travail')}">
      <li><b>01</b><span>{t('Discover', 'Découvrir')}</span></li><li><b>02</b><span>{t('Audit', 'Auditer')}</span></li><li><b>03</b><span>{t('Design', 'Concevoir')}</span></li><li><b>04</b><span>{t('Validate in EVE-NG', 'Valider sous EVE-NG')}</span></li><li><b>05</b><span>{t('Document &amp; hand over', 'Documenter &amp; transmettre')}</span></li>
    </ol></div>'''

    # ───────── 3. expertise explorer ─────────
    EXP = {
        "routing": (t('Campus and multisite designs that scale, with redundancy at every layer: VLAN segmentation, OSPF and BGP, gateway high availability and loop protection.',
                      'Des architectures campus et multisites qui passent à l’échelle, redondantes à chaque couche : segmentation VLAN, OSPF et BGP, haute disponibilité des passerelles et protection contre les boucles.'),
                    ["VLAN 802.1Q", "STP / RSTP / MSTP", "EtherChannel / LACP", "OSPF", "BGP", "EIGRP", "PBR", "IPv6", "HSRP / VRRP", "BFD"], ["OSPF", "BGP", "VLAN 802.1Q"],
                    [("case", "lan-optimization"), ("lab", "bgp"), ("lab", "ospf"), ("lab", "switching-resilience"), ("tool", "subnet")]),
        "security": (t('Perimeter and internal security on FortiGate: zone-based policies, DMZ design, IPS and application control, least-privilege segmentation and device hardening.',
                       'Sécurité périmétrique et interne sur FortiGate : politiques par zone, conception DMZ, IPS et contrôle applicatif, segmentation au moindre privilège et durcissement.'),
                     [t('FortiGate firewalls', 'Pare-feu FortiGate'), t('DMZ &amp; zone policies', 'DMZ &amp; politiques par zone'), "IDS / IPS", t('App control', 'Contrôle applicatif'), "ACL", "DHCP snooping", "DAI", t('Hardening', 'Durcissement'), "FortiGate HA"],
                     [t('FortiGate firewalls', 'Pare-feu FortiGate'), "FortiGate HA"],
                     [("case", "sdwan"), ("lab", "fortigate-ha"), ("lab", "vlan"), ("tool", "wildcard")]),
        "sdwan": (t('WAN that reacts in seconds, not minutes: Fortinet SD-WAN with SLA probes, dual-ISP designs, encrypted IPsec overlays and dynamic routing in every tunnel.',
                    'Un WAN qui réagit en secondes, pas en minutes : SD-WAN Fortinet avec sondes SLA, double opérateur, overlays IPsec chiffrés et routage dynamique dans chaque tunnel.'),
                  ["Fortinet SD-WAN", t('SLA probes', 'Sondes SLA'), t('Dual-ISP design', 'Double opérateur'), "IPsec IKEv1/v2", "SSL VPN", "GRE over IPsec", t('BGP over IPsec', 'BGP sur IPsec'), "FortiManager", "FortiAnalyzer", "QoS"],
                  ["Fortinet SD-WAN", "IPsec IKEv1/v2"],
                  [("case", "sdwan"), ("lab", "sdwan-failover"), ("lab", "ipsec"), ("tool", "mss")]),
        "cloud": (t('On-premises networks extended into the cloud the way enterprises need it: route-based IPsec, BGP everywhere, strict prefix filtering and one monitoring view.',
                    'Des réseaux locaux étendus vers le cloud comme l’exigent les entreprises : IPsec route-based, BGP partout, filtrage strict des préfixes et une seule vue de supervision.'),
                  ["Azure VPN Gateway", "AWS Transit Gateway", "Aviatrix", t('BGP route filtering', 'Filtrage BGP'), t('MSS clamping', 'Ajustement du MSS'), t('Hybrid architecture', 'Architecture hybride')],
                  ["Azure VPN Gateway", "AWS Transit Gateway"],
                  [("case", "hybrid-cloud"), ("lab", "ipsec"), ("lab", "bgp"), ("tool", "ipv6")]),
        "ops": (t('Visibility and repeatability: SNMPv3 monitoring, alerts that open tickets automatically, and Ansible for backups and standard changes.',
                  'Visibilité et reproductibilité : supervision SNMPv3, alertes qui ouvrent des tickets automatiquement, et Ansible pour les sauvegardes et changements standard.'),
                ["Zabbix", "PRTG", "ManageEngine OpManager", "GLPI", "SNMPv3", "Ansible", "Bash", "Windows Server", "Linux", "EVE-NG"],
                ["Zabbix", "PRTG", "GLPI"],
                [("case", "monitoring-stack"), ("lab", "snmp-zabbix"), ("lab", "ansible-network"), ("tool", "vlsm")]),
    }
    TOOLN = {"subnet": t('IPv4 subnet calculator', 'Calcul de sous-réseau IPv4'), "ipv6": t('IPv6 calculator', 'Calcul IPv6'), "vlsm": t('VLSM planner', 'Planificateur VLSM'),
             "wildcard": t('Wildcard &amp; ACL helper', 'Assistant wildcard &amp; ACL'), "mss": "IPsec MTU / MSS"}

    def rel_link(kind, key):
        if kind == "case": return f'<a href="projects/{key}.html"><span class="rl-type">{t("Case study", "Étude de cas")}</span>{t(*P[key]["title"])}{ico("arrow", 14)}</a>'
        if kind == "lab": return f'<a href="labs/{key}.html"><span class="rl-type">{t("Lab", "Lab")}</span>{t(*LB[key]["title"])}{ico("arrow", 14)}</a>'
        return f'<a href="tools.html#{key}"><span class="rl-type">{t("Tool", "Outil")}</span>{TOOLN[key]}{ico("arrow", 14)}</a>'

    tabs = "".join(f'<button type="button" role="tab" id="xt-{k}" aria-controls="expertise-{k}" class="xt{" on" if i == 0 else ""}" aria-selected="{"true" if i == 0 else "false"}"><span class="xt-ico">{ico(k)}</span><span><b>{t(*n)}</b><small>{t(*d)}</small></span></button>'
                   for i, (k, n, d) in enumerate(EXPERTISE))
    panels = "".join(f"""
        <div class="xp" role="tabpanel" id="expertise-{k}" aria-labelledby="xt-{k}"{'' if i == 0 else ' hidden'}>
          <span class="xp-ico">{ico(k, 26)}</span>
          <h3>{t(*n)}</h3>
          <p>{EXP[k][0]}</p>
          {chips(EXP[k][1], EXP[k][2])}
          <div class="xp-rel"><span class="xp-rel-h">{t('Explore related work', 'Explorer les contenus liés')}</span>{''.join(rel_link(a, b) for a, b in EXP[k][3])}</div>
        </div>""" for i, (k, n, d) in enumerate(EXPERTISE))
    expertise = f"""
<section class="band alt" id="expertise">
  <div class="wrap">
    <div class="band-head reveal">
      <div><span class="kicker">{t('Expertise', 'Expertise')}</span><h2>{t('End-to-end expertise, from layer 2 to the cloud', 'Une expertise de bout en bout, de la couche 2 au cloud')}</h2></div>
      <p>{t('Pick a domain to see what I do there, the technologies I use and where to see it in practice.', 'Choisissez un domaine pour voir ce que j’y fais, les technologies utilisées et où les voir en pratique.')}</p>
    </div>
    <div class="explorer reveal">
      <div class="xt-list" role="tablist" aria-label="{t('Expertise domains', 'Domaines d’expertise')}">{tabs}</div>
      <div class="xp-wrap">{panels}
      </div>
    </div>
  </div>
</section>"""

    # ───────── 4. featured work ─────────
    arts = {
        "sdwan": ILL["sdwan"], "hybrid-cloud": ILL["cloud"],
        "lan-optimization": '<svg viewBox="0 0 320 160" aria-hidden="true"><g class="il-line"><path d="M160 34L96 80M160 34L224 80M96 80L60 126M96 80L132 126M224 80L188 126M224 80L260 126"/></g><g class="il-card"><rect x="134" y="20" width="52" height="26" rx="6"/><rect x="72" y="68" width="48" height="24" rx="6"/><rect x="200" y="68" width="48" height="24" rx="6"/><rect x="42" y="118" width="36" height="20" rx="5"/><rect x="114" y="118" width="36" height="20" rx="5"/><rect x="170" y="118" width="36" height="20" rx="5"/><rect x="242" y="118" width="36" height="20" rx="5"/></g><path d="M134 33h52" class="il-strong"/></svg>',
        "monitoring-stack": '<svg viewBox="0 0 320 160" aria-hidden="true"><rect x="30" y="24" width="260" height="112" rx="10" class="il-card"/><path d="M50 52h220" class="il-dash"/><polyline points="50,116 82,104 106,108 130,86 156,94 182,64 206,76 232,46 252,98 270,92" class="il-strong" fill="none"/><circle cx="232" cy="46" r="6" class="il-alert"/></svg>',
    }
    big = ""
    for i, pid in enumerate(["sdwan", "hybrid-cloud"]):
        p = P[pid]
        facts = "".join(f"<div><b>{a}</b><span>{t(*b)}</span></div>" for a, b in p["facts"])
        big += f"""
    <article class="split{' rev' if i else ''} reveal">
      <div class="split-art">{arts[pid]}</div>
      <div class="split-copy">
        <span class="kicker">{t('Case study', 'Étude de cas')} · {p['tagline']}</span>
        <h3>{t(*p['title'])}</h3>
        <p>{t(*p['card'])}</p>
        <div class="split-facts">{facts}</div>
        <a class="btn primary" href="projects/{pid}.html">{t('Read the case study', 'Lire l’étude de cas')} {ico('arrow', 15)}</a>
      </div>
    </article>"""
    small = "".join(f"""
      <a class="card-x reveal" href="projects/{pid}.html">
        <div class="cx-art">{arts[pid]}</div>
        <span class="kicker">{P[pid]['tagline']}</span>
        <h3>{t(*P[pid]['title'])}</h3><p class="clamp">{t(*P[pid]['card'])}</p>
        <span class="link-arrow">{t('Read the case study', 'Lire l’étude de cas')} {ico('arrow', 15)}</span>
      </a>""" for pid in ["sdwan", "hybrid-cloud", "lan-optimization", "monitoring-stack"])
    work = f"""
<section class="band" id="work">
  <div class="wrap">
    <div class="band-head reveal">
      <div><span class="kicker">{t('Featured work', 'Réalisations')}</span><h2>{t('Real migrations, validated designs', 'Des migrations réelles, des architectures validées')}</h2></div>
      <p>{t('Each project has a full case study: context, architecture, configuration, validation and lessons learned.', 'Chaque projet a son étude de cas complète : contexte, architecture, configuration, validation et retours d’expérience.')}</p>
    </div>
    <div class="cx-grid cx-4">{small}
    </div>
  </div>
</section>"""

    # ───────── 5. live demo band ─────────
    demo = f"""
<section class="demo-band" id="demo">
  <div class="wrap demo-grid">
    <div class="demo-copy reveal">
      <span class="kicker">{t('Live demo', 'Démo interactive')}</span>
      <h2>{t('See SD-WAN failover in action', 'Voyez une bascule SD-WAN en direct')}</h2>
      <p>{t('Three branches with two ISPs each, an HQ hub and IPsec/BGP tunnels to Azure and AWS. Cut a link and watch traffic move to the backup path while the SLA graph reacts.',
            'Trois agences avec deux FAI chacune, un hub au siège et des tunnels IPsec/BGP vers Azure et AWS. Coupez un lien : le trafic bascule sur le chemin de secours et le graphe SLA réagit.')}</p>
      <div class="cta"><button class="btn primary lg" type="button" id="demoLaunch" aria-controls="topoFig" aria-expanded="false">{t('Launch the live demo', 'Lancer la démo')} <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></button><a class="link-arrow light" href="projects/sdwan.html">{t('How it was built', 'Comment c’est construit')} {ico('arrow', 15)}</a></div>
    </div>
    <button class="demo-teaser reveal" type="button" id="demoTeaser" aria-controls="topoFig"><span class="dt-art">{ILL['sdwan']}</span><span class="dt-play"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></span><span class="dt-txt">{t('Click to start the simulation', 'Cliquez pour lancer la simulation')}</span></button>
    <figure class="topo" id="topoFig" hidden aria-label="{t('Interactive SD-WAN and hybrid cloud topology simulation', 'Simulation interactive SD-WAN et cloud hybride')}">
      <div class="topo-head"><span class="t">{t('SD-WAN overlay · hub-and-spoke + hybrid cloud', 'Overlay SD-WAN · étoile + cloud hybride')}</span><span class="live"><span class="led"></span><span id="liveTxt">…</span></span><button class="fs-btn" id="fsBtn" type="button" aria-label="{t('Full screen', 'Plein écran')}" title="{t('Full screen', 'Plein écran')}"><svg class="i-open" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg><svg class="i-close" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg><span>{t('Full screen', 'Plein écran')}</span></button></div>
      <svg id="topo" viewBox="0 0 790 420" role="img" aria-label="{t('Three branch sites with two ISP links each to an HQ hub, which connects to Azure and AWS over IPsec with BGP', 'Trois agences avec deux liens FAI chacune vers un hub HQ, relié à Azure et AWS en IPsec avec BGP')}"><g id="links"></g><g id="pkts"></g><g id="nodes"></g></svg>
      <div class="legend"><span><i style="--c:#1558e8"></i>{t('Active path', 'Chemin actif')}</span><span><i class="d" style="--c:#94a3b8"></i>{t('Standby', 'Secours')}</span><span><i class="d" style="--c:#7c3aed"></i>IPsec + BGP</span><span><i class="d" style="--c:#ef4444"></i>{t('Down', 'Coupé')}</span><span><i style="--c:#f59e0b"></i>{t('Out of SLA', 'Hors SLA')}</span></div>
      <div class="sla"><div class="sla-head"><span>{t('SLA probe latency', 'Latence des sondes SLA')} · <select id="slaSite" aria-label="{t('Site', 'Agence')}"><option value="A">SITE-A</option><option value="B">SITE-B</option><option value="C">SITE-C</option></select></span><span class="vals"><span style="color:var(--green)">ISP-1 <b id="slaV1">—</b></span><span style="color:var(--violet)">ISP-2 <b id="slaV2">—</b></span><span style="color:var(--red)">{t('threshold 100 ms', 'seuil 100 ms')}</span></span></div><svg id="slaSvg" viewBox="0 0 400 58" preserveAspectRatio="none" aria-hidden="true"></svg></div>
      <div class="topo-state" id="topoState" aria-live="polite"></div>
      <div class="topo-ctl"><button class="warn" id="failIsp1">{t('Cut ISP-1 on all sites', 'Couper ISP-1 partout')}</button><button class="warn soft" id="degIsp1">{t('Degrade ISP-1 (latency + loss)', 'Dégrader ISP-1 (latence + pertes)')}</button><button id="restore">{t('Restore', 'Rétablir')}</button><span class="hint">{t('Timestamps are simulation time. The ≈1.5 s figure is a separate EVE-NG measurement.', 'Les horodatages sont en temps simulé. Le chiffre ≈1,5 s est une mesure EVE-NG distincte.')}</span></div>
      <div class="log" id="log" aria-live="polite"></div>
    </figure>
  </div>
</section>"""

    # ───────── 6. about + journey ─────────
    jobs = [
        ("2023", t('Network Engineer Intern', 'Stagiaire ingénieur réseau'), "3K Solutions · " + t('Algeria', 'Algérie'),
         t('Cisco configuration: IP addressing, VLANs, static routing, connectivity testing.', 'Configuration Cisco : adressage IP, VLAN, routage statique, tests de connectivité.'), False),
        ("2023–2025", t('Team Leader &amp; Network Security Project Lead', 'Chef d’équipe &amp; chef de projet sécurité réseau'), "Condor Electronics · " + t('Algeria', 'Algérie'),
         t('Led 4 technicians and 2 engineers on a multisite industrial network; migrated intersite links to Fortinet SD-WAN with Ubiquiti backup; audited VLAN, ACL and OSPF; handled Zabbix/PRTG alerts and GLPI tickets.',
           'Encadrement de 4 techniciens et 2 ingénieurs sur un réseau industriel multisite ; migration vers le SD-WAN Fortinet avec secours Ubiquiti ; audit VLAN, ACL et OSPF ; alertes Zabbix/PRTG et tickets GLPI.'), False),
        ("2026", t('Assistant Network &amp; Security Project Manager', 'Assistant chef de projet réseaux &amp; sécurité'), t('SGHP · France · internship', 'SGHP · France · stage'),
         t('Supported a migration from on-premises infrastructure to the cloud.', 'Accompagnement d’une migration d’infrastructure locale vers le cloud.'), False),
        (t('2026 – now', '2026 – auj.'), t('Network &amp; Security Engineer', 'Ingénieur réseaux &amp; sécurité'), t('Independent · France', 'Indépendant · France'),
         t('Audits of network and security configurations, firewall and VPN reviews, SD-WAN and cloud connectivity assessments, with documentation.', 'Audits de configurations réseau et sécurité, revues pare-feu et VPN, évaluations SD-WAN et cloud, avec documentation.'), True),
    ]
    journey = "".join(f"""
      <li class="jr{' now' if now else ''} reveal"><span class="jr-year">{y}</span><details class="jr-card" open><summary><span class="jr-sum"><h3>{ti}</h3><span class="jr-org">{org}</span></span>{'<span class="pill-now">' + t('current', 'actuel') + '</span>' if now else ''}<svg class="more-chev" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 9l6 6 6-6"/></svg></summary><p>{de}</p></details></li>""" for y, ti, org, de, now in jobs)
    about = f"""
<section class="band" id="about">
  <div class="wrap about-v">
    <div class="reveal">
      <span class="kicker">{t('About', 'À propos')}</span>
      <h2>{t('From network operations to project delivery', 'De l’exploitation réseau au pilotage de projets')}</h2>
      <p class="lead">{t('My core is Cisco routing &amp; switching and Fortinet security across multisite networks. At Condor Electronics I became a team leader and moved intersite connectivity to Fortinet SD-WAN. Today I extend on-prem networks into Azure and AWS, and an MBA in project management completes the picture.',
                         'Mon socle : routage &amp; commutation Cisco et sécurité Fortinet sur des réseaux multisites. Chez Condor Electronics, je suis devenu chef d’équipe et j’ai migré l’interconnexion vers le SD-WAN Fortinet. Aujourd’hui, j’étends les réseaux locaux vers Azure et AWS, et un MBA en management de projet complète le profil.')}</p>
      <dl class="glance-row">
        <div><dt>{t('Based in', 'Basé à')}</dt><dd>Paris, France</dd></div>
        <div><dt>{t('Languages', 'Langues')}</dt><dd>{t('French · English', 'Français · Anglais')}</dd></div>
        <div><dt>{t('Looking for', 'Recherche')}</dt><dd>{t('Network, Security or Cloud role', 'Poste Réseaux, Sécurité ou Cloud')}</dd></div>
      </dl>
    </div>
    <div id="experience">
      <span class="kicker">{t('Experience', 'Expérience')}</span>
      <ol class="journey">{journey}
      </ol>
    </div>
  </div>
</section>"""

    # ───────── 7. resource center ─────────
    res = []
    for p in PROJECTS:
        res.append(("case", t('Case study', 'Étude de cas'), t(*p['title']), t(*p['card']), f"projects/{p['id']}.html", p['tagline']))
    for i, l in enumerate(LABS):
        res.append(("lab", t('Lab guide', 'Guide de lab') + f" {i + 1:02d}", t(*l['title']), t(*l['focus']), f"labs/{l['id']}.html", f"{t(*l['level'])} · {l['time']}"))
    for k, n in TOOLN.items():
        res.append(("tool", t('Tool', 'Outil'), n, t('Free, runs in your browser, no data sent.', 'Gratuit, dans votre navigateur, aucune donnée envoyée.'), f"tools.html#{k}", t('Network toolkit', 'Outils réseau')))
    cards = "".join(f"""
      <a class="res {k}" data-k="{k}" href="{h}"><span class="res-top"><span class="res-ico">{ico({'case': 'case', 'lab': 'lab', 'tool': 'tool'}[k])}</span><span class="res-type">{ty}</span></span><b>{ti}</b><span class="res-desc">{de}</span><span class="res-meta">{me}</span></a>"""
                    for k, ty, ti, de, h, me in res)
    resources = f"""
<section class="band alt" id="resources">
  <div class="wrap">
    <div class="band-head reveal">
      <div><span class="kicker">{t('Resource center', 'Centre de ressources')}</span><h2>{t('Guides, case studies and tools', 'Guides, études de cas et outils')}</h2></div>
      <p>{t('Everything I publish, in one place. Lab guides cover topology, configs, verification and break/fix exercises.', 'Tout ce que je publie, au même endroit. Les guides de lab couvrent topologie, configurations, vérifications et exercices de panne.')}</p>
    </div>
    <div class="res-filter reveal" role="group" aria-label="{t('Filter resources', 'Filtrer les ressources')}">
      <button type="button" class="on" data-f="all">{t('All', 'Tout')} <i>{len(res)}</i></button>
      <button type="button" data-f="case">{t('Case studies', 'Études de cas')} <i>{len(PROJECTS)}</i></button>
      <button type="button" data-f="lab">{t('Lab guides', 'Guides de lab')} <i>{len(LABS)}</i></button>
      <button type="button" data-f="tool">{t('Tools', 'Outils')} <i>{len(TOOLN)}</i></button>
    </div>
    <div class="res-grid" id="resGrid">{cards}
    </div>
    <div class="res-more"><button type="button" class="btn" id="resMore">{t('Show all resources', 'Afficher toutes les ressources')}</button></div>
  </div>
</section>"""

    # ───────── 8. credentials ─────────
    creds = f"""
<section class="band" id="certs">
  <div class="wrap">
    <div class="band-head reveal">
      <div><span class="kicker">{t('Credentials', 'Certifications &amp; formation')}</span><h2>{t('A technical foundation. A project mindset.', 'Un socle technique. Un esprit projet.')}</h2></div>
      <p>{t('Vendor certifications and academy training, a Master’s in networks and an MBA in project management.', 'Certifications constructeur et formations, un Master réseaux et un MBA en management de projet.')}</p>
    </div>
    <div class="cred-grid reveal">
      <div class="cred"><span class="cred-v" style="--c:#6d28d9">Aviatrix</span><b>Multicloud Network Associate</b><small>{t('Certification', 'Certification')}</small></div>
      <div class="cred"><span class="cred-v" style="--c:#c7000b">Huawei</span><b>HCIA Cloud Computing</b><small>{t('Certification', 'Certification')}</small></div>
      <div class="cred"><span class="cred-v" style="--c:#c7000b">Huawei</span><b>HCIA Routing &amp; Switching</b><small>{t('Certification', 'Certification')}</small></div>
    </div>
    <div class="cred-grid reveal" style="margin-top:16px"><div class="cred"><span class="cred-v" style="--c:#0a7ea4">Cisco NetAcad</span><b>CCNP: Core Networking</b><small>{t('Academy training', 'Formation académique')}</small></div>
      <div class="cred"><span class="cred-v" style="--c:#0a7ea4">Cisco NetAcad</span><b>CCNA: SRWE</b><small>{t('Academy training', 'Formation académique')}</small></div>
      <div class="cred"><span class="cred-v" style="--c:#0a7ea4">Cisco NetAcad</span><b>Network Defense · Network Security</b><small>{t('Academy training', 'Formation académique')}</small></div></div><div class="edu-row">
      <div class="edu"><span>2024 – 2026</span><b>{t('MBA, Management &amp; Project Management', 'MBA Management &amp; Gestion de projet')}</b></div>
      <div class="edu"><span>2021 – 2023</span><b>{t('Master’s in Networks &amp; Telecommunications', 'Master Réseaux &amp; Télécommunications')}</b><small>{t('ENIC-NARIC France: comparable to level 7', 'ENIC-NARIC France : comparable au niveau 7')}</small></div>
      <div class="edu next"><span>{t('Next step', 'Prochaine étape')}</span><b>{t('Fortinet FCP · Cisco CCNA exams', 'Examens Fortinet FCP · Cisco CCNA')}</b></div></div>
    </div>
</section>"""

    # ───────── 9. CTA band + contact ─────────
    cta = f"""
<section class="cta-band">
  <div class="wrap cta-inner reveal">
    <div><h2>{t('Let’s build a network that stays up.', 'Construisons un réseau qui tient.')}</h2><p>{t('Hiring, planning an audit or migrating to SD-WAN or the cloud? Let’s talk.', 'Un recrutement, un audit ou une migration SD-WAN ou cloud ? Parlons-en.')}</p></div>
    <div class="cta"><a class="btn white lg" href="contact.html">{t('Contact me', 'Me contacter')}</a><a class="btn ghost lg" href="{cv_main}" download>{t('Download CV', 'Télécharger le CV')}</a><a class="btn ghost lg" href="cv.html">{t('Web CV', 'CV web')}</a></div>
  </div>
</section>"""
    contact = f"""
<section class="band" id="contact">
  <div class="wrap contact">
    <div class="reveal">
      <span class="kicker">Contact</span>
      <h2>{t('Let’s talk infrastructure', 'Parlons infrastructure')}</h2>
      <p class="lead">{t('A role, an audit or a network that needs fixing? I usually reply within one business day.', 'Un poste, un audit ou un réseau à remettre d’aplomb ? Je réponds généralement sous un jour ouvré.')}</p>
      <div class="clinks">
        <a class="clink" href="mailto:{EMAIL}"><span class="ico">{ico('mail')}</span><div><small>EMAIL</small><span>{EMAIL}</span></div><button class="copy" type="button" data-copy="{EMAIL}">{t('copy', 'copier')}</button></a>
        <a class="clink" href="{LINKEDIN}" target="_blank" rel="noopener"><span class="ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg></span><div><small>LINKEDIN</small><span>in/tarek-medjoub</span></div></a>
        <div class="clink" style="cursor:default"><span class="ico"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></span><div><small>{t('LOCATION', 'LOCALISATION')}</small><span>Paris, France</span></div></div>
      </div>
    </div>
    <div class="form-card reveal">
      <h3>{t('Send a message', 'Envoyer un message')}</h3>
      <form class="cf" id="cf">
        <div class="grid2">
          <div><label for="cfName">{t('Name', 'Nom')} <span class="req" aria-hidden="true">*</span></label><input id="cfName" required autocomplete="name"></div>
          <div><label for="cfEmail">Email <span class="req" aria-hidden="true">*</span></label><input id="cfEmail" type="email" required autocomplete="email" placeholder="{t('you@company.com', 'vous@entreprise.fr')}" aria-describedby="cfEmailErr"><span class="ferr" id="cfEmailErr" role="alert"></span></div>
        </div>
        <div class="grid2">
          <div><label for="cfOrg">{t('Company', 'Entreprise')}</label><input id="cfOrg" autocomplete="organization"></div>
          <div><label for="cfTopic">{t('Topic', 'Sujet')}</label><select id="cfTopic"><option>{t('Job opportunity', 'Opportunité de poste')}</option><option>{t('Network / security audit', 'Audit réseau / sécurité')}</option><option>{t('SD-WAN or VPN project', 'Projet SD-WAN ou VPN')}</option><option>{t('Cloud connectivity', 'Connectivité cloud')}</option><option>{t('Something else', 'Autre')}</option></select></div>
        </div>
        <div><label for="cfMsg">Message <span class="req" aria-hidden="true">*</span></label><textarea id="cfMsg" required></textarea></div>
        <button class="btn primary" type="submit" style="justify-self:start">{t('Send message', 'Envoyer le message')} {ico('arrow', 15)}</button>
        <span class="cf-hint">{t('* required. Opens your email client with the message pre-filled, including your address so I can reply.', '* obligatoire. Ouvre votre messagerie avec le message pré-rempli, votre adresse comprise pour que je puisse répondre.')}</span>
      </form>
    </div>
  </div>
</section>"""

    # ───────── problem / services / method (homepage) ─────────
    QS = [t('Does one ISP failure still take a site offline for minutes?', 'Une panne d’opérateur coupe-t-elle encore un site pendant plusieurs minutes ?'),
          t('Are your firewall rules full of <code>any/any</code> that nobody dares to remove?', 'Vos règles de pare-feu sont-elles pleines de <code>any/any</code> que personne n’ose supprimer ?'),
          t('Do users report outages before your monitoring does?', 'Vos utilisateurs signalent-ils les pannes avant votre supervision ?')]
    problem = f"""
<section class="xb" id="problem">
  <div class="wrap xb-2">
    <div class="reveal"><span class="xk">{t('When the network becomes the problem', 'Quand le réseau devient le problème')}</span>
      <h2 class="xh">{t('Is your network one outage away from a bad day?', 'Votre réseau peut-il résister à une panne critique ?')}</h2></div>
    <div class="reveal">
      <ol class="qs">{''.join(f'<li><b>{i + 1:02d}</b><span>{q}</span></li>' for i, q in enumerate(QS))}</ol>
      <p class="qs-p">{t('I review what you have, find what puts uptime and security at risk, and tell you what to fix first.', 'J’analyse votre existant, je repère ce qui menace la disponibilité et la sécurité, et je vous dis quoi corriger en premier.')}</p>
      <a class="qs-a" href="contact.html">{t('Request a network audit', 'Demander un audit réseau')} {ico('arrow', 16)}</a>
    </div>
  </div>
</section>"""

    SV = [("security", t('Firewall policy review', 'Revue des politiques de pare-feu'), t('FortiGate rule bases, zones, DMZ and IPS profiles: tighter policy, less exposure.', 'Règles FortiGate, zones, DMZ et profils IPS : moins de règles larges, moins d’exposition.')),
          ("sdwan", t('VPN &amp; SD-WAN design', 'Conception VPN &amp; SD-WAN'), t('Dual-ISP designs, SLA rules and IPsec overlays that fail over in seconds.', 'Double opérateur, règles SLA et overlays IPsec qui basculent en quelques secondes.')),
          ("cloud", t('Hybrid cloud connectivity', 'Connectivité cloud hybride'), t('Route-based IPsec and BGP to Azure and AWS, with strict prefix filtering.', 'IPsec route-based et BGP vers Azure et AWS, avec filtrage strict des préfixes.')),
          ("ops", t('Monitoring &amp; alerting', 'Supervision &amp; alertes'), t('Zabbix and PRTG with alerts that open GLPI tickets automatically.', 'Zabbix et PRTG avec des alertes qui ouvrent automatiquement des tickets GLPI.'))]
    svc2 = f"""
<section class="xb xb-line" id="services">
  <div class="wrap">
    <div class="xhead reveal"><h2 class="xh xl">{t('Engineering services', 'Mes domaines d’intervention')}</h2><span class="xk">{t('Services', 'Services')}</span></div>
    <div class="sv">
      <div class="sv-feat reveal">
        <span class="sv-fi">{ico('routing', 30)}</span>
        <h3>{t('Network &amp; security audit', 'Audit réseau &amp; sécurité')}</h3>
        <p>{t('I review switching, routing, firewall and VPN configurations against best practice, and hand you a prioritised list of what to fix first.', 'Je passe en revue commutation, routage, pare-feu et VPN face aux bonnes pratiques, et je vous remets une liste priorisée de ce qu’il faut corriger en premier.')}</p>
        <a class="pill" href="contact.html">{t('Request an audit', 'Demander un audit')}</a>
      </div>
      <div class="sv-list">{''.join(f'<a class="sv-row reveal" href="about.html#expertise-{k}"><span class="sv-i">{ico(k, 30)}</span><span><b>{ti}</b><small>{de}</small><em>{t("Explore the service", "Découvrir le service")}</em></span></a>' for k, ti, de in SV)}</div>
    </div>
  </div>
</section>"""

    MI = {"talk": "M4 5h16v10H9l-5 4zM8 9h8M8 12h5", "search": "M10 4a6 6 0 1 1 0 12 6 6 0 0 1 0-12zM20 20l-5.6-5.6", "design": "M4 20l4-1 11-11-3-3L5 16zM14 6l3 3",
          "lab": "M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3", "rocket": "M12 15l-3-3c1-5 4-8 10-9-1 6-4 9-9 10zM9 12l-4 1 2-4h4M12 15l-1 4 4-2v-4", "doc": "M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6"}
    STEPS = [("talk", t('Understand', 'Comprendre'), t('What must stay up, and what are the constraints?', 'Qu’est-ce qui doit rester en ligne, et avec quelles contraintes ?')),
             ("search", t('Audit', 'Auditer'), t('How is the network really configured today?', 'Comment le réseau est-il réellement configuré aujourd’hui ?')),
             ("design", t('Design', 'Concevoir'), t('Which architecture fixes the root cause?', 'Quelle architecture règle la cause, pas le symptôme ?')),
             ("lab", t('Validate', 'Valider'), t('Does it hold in EVE-NG before touching production?', 'Est-ce que ça tient sous EVE-NG avant de toucher la production ?')),
             ("rocket", t('Deploy', 'Déployer'), t('How do we migrate with no surprise downtime?', 'Comment migrer sans coupure surprise ?')),
             ("doc", t('Hand over', 'Transmettre'), t('Can your team run it without me?', 'Votre équipe peut-elle l’exploiter sans moi ?'))]
    method = f"""
<section class="mb" id="method">
  <div class="wrap">
    <div class="xhead reveal"><div><span class="xk">{t('Method', 'Méthode')}</span><h2 class="xh xl">{t('From audit to handover', 'De l’audit à la passation')}</h2></div>
      <p>{t('A repeatable method: find what needs to change, prove it in the lab, then roll it out and document it.', 'Une méthode reproductible : identifier ce qui doit changer, le prouver en lab, puis le déployer et le documenter.')}</p></div>
    <div class="mb-grid">{''.join(f'<div class="mb-c reveal"><div class="mb-top"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{MI[k]}"/></svg><span>{i + 1:02d}</span></div><h3>{ti}</h3><p>{q}</p></div>' for i, (k, ti, q) in enumerate(STEPS))}</div>
  </div>
</section>"""

    # ───────── homepage (recruiter-first order) ─────────
    STACK = [
        ("platforms", t('Platforms', 'Plateformes'), [
            ("FortiGate", t('Firewall · SD-WAN · HA', 'Pare-feu · SD-WAN · HA')), ("FortiManager", t('Central policy &amp; config', 'Politiques &amp; config centralisées')),
            ("FortiAnalyzer", t('Logs &amp; reporting', 'Logs &amp; rapports')), ("Cisco IOS / IOS-XE", t('Routing &amp; switching', 'Routage &amp; commutation')),
            ("Huawei", t('Routing &amp; switching', 'Routage &amp; commutation')), ("Ubiquiti", t('Backup WAN links', 'Liens WAN de secours')),
            ("Windows Server", "AD · DNS · DHCP · GPO"), ("Linux", t('Servers &amp; tooling', 'Serveurs &amp; outillage'))]),
        ("protocols", t('Protocols', 'Protocoles'), [
            ("OSPF", "L3 · IGP"), ("BGP", "L3 · EGP"), ("EIGRP", "L3 · IGP"), ("MPLS · LDP", "L2.5"), ("MP-BGP VPNv4", "L3VPN"),
            ("IPsec IKEv1/v2", "VPN"), ("GRE", t('Tunnel', 'Tunnel')), ("BFD", t('Fast detection', 'Détection rapide')),
            ("HSRP / VRRP", t('Gateway HA', 'Passerelle HA')), ("802.1Q", "L2 · VLAN"), ("STP / RSTP / MSTP", "L2"), ("LACP", "L2 · EtherChannel"),
            ("PBR", t('Policy routing', 'Routage par politique')), ("IPv6", "L3"), ("SNMPv3", t('Monitoring', 'Supervision'))]),
        ("security", t('Security', 'Sécurité'), [
            (t('Zone policies &amp; DMZ', 'Politiques par zone &amp; DMZ'), "FortiGate"), ("IDS / IPS", t('Threat prevention', 'Prévention des menaces')),
            (t('App control', 'Contrôle applicatif'), "FortiGate"), ("ACL", t('Filtering', 'Filtrage')), ("SSL VPN", t('Remote access', 'Accès distant')),
            ("DHCP snooping", "L2"), ("DAI", t('ARP inspection', 'Inspection ARP')), (t('Segmentation', 'Segmentation'), t('Least privilege', 'Moindre privilège')),
            (t('Hardening', 'Durcissement'), t('Devices &amp; management plane', 'Équipements &amp; plan de gestion'))]),
        ("cloud", "Cloud", [
            ("Azure VPN Gateway", t('Route-based · BGP', 'Route-based · BGP')), ("AWS Transit Gateway", t('VPN attachments · BGP', 'Attaches VPN · BGP')),
            ("Aviatrix", t('Multicloud networking', 'Réseau multicloud')), (t('BGP route filtering', 'Filtrage BGP'), t('Prefix lists in &amp; out', 'Prefix-lists entrée &amp; sortie')),
            (t('MSS clamping', 'Ajustement du MSS'), t('IPsec MTU issues', 'Problèmes de MTU IPsec'))]),
        ("tools", t('Tools &amp; automation', 'Outils &amp; automatisation'), [
            ("Zabbix", t('SNMPv3 monitoring', 'Supervision SNMPv3')), ("PRTG", t('WAN &amp; latency sensors', 'Capteurs WAN &amp; latence')),
            ("ManageEngine OpManager", t('Network monitoring', 'Supervision réseau')), ("GLPI", t('ITSM · tickets', 'ITSM · tickets')),
            ("Ansible", t('Backups &amp; standard changes', 'Sauvegardes &amp; changements standard')), ("Bash", t('Scripting', 'Scripts')),
            ("EVE-NG", t('Validation before production', 'Validation avant production')), ("Wireshark", t('Packet analysis', 'Analyse de paquets'))]),
    ]
    SD = {k: items for k, _, items in STACK}
    ROWS = [("r", SD["platforms"] + SD["cloud"]), ("l", SD["protocols"]), ("r", SD["security"] + SD["tools"])]
    def mq_row(d, items):
        li = ''.join(f'<li><b>{a}</b><small>{b}</small></li>' for a, b in items)
        return f'<div class="mq mq-{d}"><ul class="mq-t">{li}</ul><ul class="mq-t" aria-hidden="true">{li}</ul></div>'
    platforms = f"""
<section class="vs mqs" aria-label="{t('Technical stack', 'Stack technique')}">
  <div class="wrap"><p class="vs-h">{t('Platforms, protocols and tools I work with', 'Plateformes, protocoles et outils que j’utilise')}</p></div>
  <div class="mq-rows">{''.join(mq_row(d, it) for d, it in ROWS)}</div>
</section>"""


    BADGE = {"sdwan": ("prod", t('Enterprise project', 'Projet en entreprise')), "hybrid-cloud": ("lab", t('Lab project', 'Projet de lab')),
             "mpls-l3vpn": ("design", t('Lab + architecture design', 'Lab + conception')), "lan-optimization": ("design", t('Architecture design', 'Conception d’architecture')),
             "monitoring-stack": ("ops", t('Operational case study', 'Cas d’exploitation'))}
    badge = lambda pid: f'<span class="cls cls-{BADGE[pid][0]}">{BADGE[pid][1]}</span>'
    sd = P["sdwan"]
    SCOPE = [(t('Challenge', 'Enjeu'), t('Static-route failover took 3–5 minutes across a multisite WAN', 'Une bascule par routes statiques de 3 à 5 minutes sur un WAN multisite')),
             (t('My role', 'Mon rôle'), t('Network security project lead, team of six', 'Chef de projet sécurité réseau, équipe de six')),
             (t('Architecture', 'Architecture'), t('Hub-and-spoke Fortinet SD-WAN', 'SD-WAN Fortinet en étoile')),
             (t('Connectivity', 'Connectivité'), t('Dual ISP, IPsec, BGP and OSPF', 'Double FAI, IPsec, BGP et OSPF')),
             (t('Validation', 'Validation'), 'EVE-NG'),
             (t('Lab result', 'Résultat en lab'), t('≈1.5 s failover (measured in EVE-NG)', 'bascule ≈1,5 s (mesurée sous EVE-NG)'))]
    featured = ""

    XP = [(t('Aug 2026 – present', 'août 2026 – aujourd’hui'), t('Network &amp; Security Engineer', 'Ingénieur réseaux &amp; sécurité'), t('Independent · 98K Solutions · France', 'Indépendant · 98K Solutions · France'),
           [t('Network and security configuration audits', 'Audits de configurations réseau et sécurité'), t('Firewall policy and VPN architecture reviews', 'Revues de politiques pare-feu et d’architectures VPN'), t('SD-WAN and cloud connectivity assessments, documented', 'Évaluations SD-WAN et connectivité cloud, documentées')], True),
          (t('Mar – Sep 2026', 'mars – sept. 2026'), t('Assistant Network &amp; Security Project Manager', 'Assistant chef de projet réseaux &amp; sécurité'), t('SGHP · France · internship', 'SGHP · France · stage'),
           [t('Supported the migration of on-premises infrastructure to the cloud', 'Accompagnement de la migration d’une infrastructure locale vers le cloud')], False),
          (t('Oct 2023 – Sep 2025', 'oct. 2023 – sept. 2025'), t('Team Leader &amp; Network Security Project Lead', 'Chef d’équipe &amp; chef de projet sécurité réseau'), t('Condor Electronics · Algeria', 'Condor Electronics · Algérie'),
           [t('Led four technicians and two engineers on a multisite industrial network', 'Encadrement de quatre techniciens et deux ingénieurs sur un réseau industriel multisite'),
            t('Led the migration of intersite links to Fortinet SD-WAN with Ubiquiti backup', 'Pilotage de la migration des liaisons intersites vers le SD-WAN Fortinet avec secours Ubiquiti'),
            t('Audited VLAN, ACL and OSPF; handled Zabbix/PRTG alerts and GLPI tickets', 'Audit VLAN, ACL et OSPF ; alertes Zabbix/PRTG et tickets GLPI')], False),
          (t('Feb – Jun 2023', 'févr. – juin 2023'), t('Network Engineering Intern', 'Stagiaire ingénieur réseau'), t('3K Solutions · Algeria', '3K Solutions · Algérie'),
           [t('Cisco configuration: IP addressing, VLANs, static routing, testing', 'Configuration Cisco : adressage IP, VLAN, routage statique, tests')], False)]
    experience = f"""
<section class="xb alt-bg" id="experience">
  <div class="wrap xp2">
    <div class="xp2-h reveal"><span class="xk">{t('Experience', 'Expérience')}</span><h2 class="xh">{t('From network operations to project leadership', 'De l’exploitation réseau au pilotage de projets')}</h2>
      <p>{t('Three years of hands-on work on multisite networks, a Master’s in Networks &amp; Telecommunications and an MBA in Project Management.', 'Trois ans d’expérience terrain sur des réseaux multisites, un Master Réseaux &amp; Télécommunications et un MBA en management de projet.')}</p>
      <div class="xp2-cta"><a class="btn primary" href="{cv_main}" download>{t('Download CV (PDF)', 'Télécharger le CV (PDF)')}</a><a class="btn" href="cv.html">{t('Web CV', 'CV web')}</a></div></div>
    <ol class="tl">{''.join(f'<li class="reveal{" now" if now else ""}"><span class="tl-d">{d}</span><h3>{ti}</h3><span class="tl-o">{org}</span><ul>{"".join(f"<li>{b}</li>" for b in bl)}</ul></li>' for d, ti, org, bl, now in XP)}</ol>
  </div>
</section>"""


    def shot(title, body, kind="term"):
        return f'<div class="shot {kind}"><div class="shot-bar"><i></i><i></i><i></i><span>{title}</span></div><div class="shot-b">{body}</div></div>'
    SH = {
        "hybrid-cloud": shot("FG-HQ · CLI", """<span class="p">FG-HQ #</span> get router info bgp summary
<span class="m">BGP router identifier 10.1.255.1, local AS 65001</span>
<span class="h">Neighbor        AS     Up/Down   State/Pfx</span>
10.100.255.30   65515  02:14:37  <span class="g">1</span>   <span class="c"># Azure</span>
169.254.10.1    64512  02:13:52  <span class="g">1</span>   <span class="c"># AWS t1</span>
169.254.11.1    64512  02:13:49  <span class="g">1</span>   <span class="c"># AWS t2</span>
<span class="m">Total number of neighbors 3</span>"""),
        "mpls-l3vpn": shot("PE1 · CLI", """<span class="p">PE1#</span> show ip route vrf CUST-A bgp
<span class="g">B</span>  192.168.20.0/24 [200/0] via 10.0.0.2
<span class="g">B</span>  10.90.0.0/24 [200/0] via 10.0.0.2  <span class="c"># shared</span>
<span class="p">PE1#</span> show mpls ldp neighbor | i Ident|State
  Peer LDP Ident: 10.0.0.11:0; Local: 10.0.0.1:0
    State: <span class="g">Oper</span>; Msgs sent/rcvd: 412/409
  Peer LDP Ident: 10.0.0.12:0; Local: 10.0.0.1:0
    State: <span class="g">Oper</span>; Msgs sent/rcvd: 405/407"""),
        "lan-optimization": shot("DIST-A1 · CLI", """<span class="p">DIST-A1#</span> show standby brief
<span class="h">Interface  Grp  Pri P State    Standby</span>
Vl10       10   110 P <span class="g">Active</span>   10.10.10.3
Vl20       20    90 P <span class="y">Standby</span>  local
Vl30       30    90 P <span class="y">Standby</span>  local
Vl40       40   110 P <span class="g">Active</span>   10.10.40.3
Vl50       50   110 P <span class="g">Active</span>   10.10.50.3
<span class="p">DIST-A1#</span> <span class="cur"></span>"""),
        "monitoring-stack": shot("Zabbix · Problems", """<div class="zx"><div class="zx-h"><span>Severity</span><span>Host</span><span>Problem</span><span>Ticket</span></div>
<div class="zx-r"><span class="sev dis">Disaster</span><span>SITE-B-FG</span><span>ISP-1 SLA down</span><span>GLPI #4821</span></div>
<div class="zx-r"><span class="sev hi">High</span><span>CORE-SW-01</span><span>Gi1/0/48 CRC errors</span><span>GLPI #4819</span></div>
<div class="zx-r"><span class="sev wa">Warning</span><span>FG-HQ</span><span>CPU &gt; 80 % (5 min)</span><span>GLPI #4817</span></div>
<div class="zx-r ok"><span class="sev ok">Resolved</span><span>DIST-B</span><span>BGP peer 10.0.0.9 up</span><span>auto-closed</span></div></div>""", "ui"),
    }
    others = ["hybrid-cloud", "mpls-l3vpn", "lan-optimization", "monitoring-stack"]
    arts.setdefault("mpls-l3vpn", '<svg viewBox="0 0 320 160" aria-hidden="true"><rect x="96" y="40" width="128" height="80" rx="14" class="il-card"/><g class="il-line"><path d="M40 50L110 66M40 110L110 94M280 50L210 66M280 110L210 94M128 80h64"/></g><circle cx="128" cy="80" r="9" class="il-ring"/><circle cx="192" cy="80" r="9" class="il-ring"/><g class="il-card"><rect x="14" y="38" width="36" height="22" rx="5"/><rect x="14" y="100" width="36" height="22" rx="5"/><rect x="270" y="38" width="36" height="22" rx="5"/><rect x="270" y="100" width="36" height="22" rx="5"/></g><path d="M160 52v-18" class="il-dash"/><circle cx="160" cy="28" r="7" class="il-dot"/></svg>')
    sd_vis = f"""<div class="ba">
        <span class="ba-k">{t('Failover time after an ISP outage', 'Temps de bascule après une panne opérateur')}</span>
        <div class="ba-row"><span class="ba-l">{t('Before', 'Avant')}<small>{t('static routes', 'routes statiques')}</small></span><span class="ba-bar"><i class="bad" style="width:100%"></i></span><b>3–5 min</b></div>
        <div class="ba-row"><span class="ba-l">{t('After', 'Après')}<small>{t('SD-WAN, lab', 'SD-WAN, lab')}</small></span><span class="ba-bar"><i class="good" style="width:3%"></i></span><b>{t('≈1.5 s', '≈1,5 s')}</b></div>
      </div>"""
    PX = [
        ("sdwan", "WAN · SD-WAN", sd_vis, [
            (t('Challenge', 'Enjeu'), t('Static-route failover took 3–5 minutes across a multisite WAN', 'Une bascule par routes statiques de 3 à 5 minutes sur un WAN multisite')),
            (t('My role', 'Mon rôle'), t('Network security project lead, team of six', 'Chef de projet sécurité réseau, équipe de six')),
            (t('Design', 'Conception'), t('Hub-and-spoke Fortinet SD-WAN, dual ISP, BGP over IPsec, OSPF', 'SD-WAN Fortinet en étoile, double FAI, BGP sur IPsec, OSPF')),
            (t('Result', 'Résultat'), t('≈1.5 s failover measured in EVE-NG before cutover', 'Bascule ≈1,5 s mesurée sous EVE-NG avant la mise en production'))], True),
        ("mpls-l3vpn", t('Service provider · MPLS', 'Opérateur · MPLS'), SH["mpls-l3vpn"], [
            (t('Challenge', 'Enjeu'), t('Two customers with the same addressing over one shared core, plus shared services', 'Deux clients au même adressage sur un cœur partagé, plus des services communs')),
            (t('My role', 'Mon rôle'), t('Designed and built end to end in the lab', 'Conception et réalisation de bout en bout en lab')),
            (t('Design', 'Conception'), t('OSPF + LDP core, MP-BGP VPNv4 through a route reflector, RT-based extranet', 'Cœur OSPF + LDP, MP-BGP VPNv4 via route reflector, extranet par route-targets')),
            (t('Result', 'Résultat'), t('Customers isolated, shared services reachable by both, no customer routes in the core', 'Clients isolés, services partagés joignables par les deux, aucune route client dans le cœur'))], False),
        ("hybrid-cloud", t('Hybrid cloud', 'Cloud hybride'), SH["hybrid-cloud"], [
            (t('Challenge', 'Enjeu'), t('Connect one site to Azure and AWS at the same time, routed and filtered', 'Relier un site à Azure et AWS en même temps, routé et filtré')),
            (t('My role', 'Mon rôle'), t('Designed and built in the lab', 'Conception et réalisation en lab')),
            (t('Design', 'Conception'), t('Route-based IPsec (IKEv2), eBGP to Azure VPN GW and AWS TGW, prefix lists in and out', 'IPsec route-based (IKEv2), eBGP vers Azure VPN GW et AWS TGW, prefix-lists en entrée et en sortie')),
            (t('Result', 'Résultat'), t('3 BGP peers up, no static routes to the cloud, no transit between clouds', '3 pairs BGP actifs, aucune route statique vers le cloud, aucun transit entre clouds'))], False),
        ("lan-optimization", t('Campus LAN', 'LAN campus'), SH["lan-optimization"], [
            (t('Challenge', 'Enjeu'), t('A flat /16: 800+ hosts in one broadcast domain', 'Un /16 à plat : plus de 800 hôtes dans un seul domaine de diffusion')),
            (t('My role', 'Mon rôle'), t('Architecture design and EVE-NG validation', 'Conception d’architecture et validation sous EVE-NG')),
            (t('Design', 'Conception'), t('3-tier core / distribution / access, VLANs, OSPF, HSRP, ACLs, SNMPv3', '3 couches cœur / distribution / accès, VLAN, OSPF, HSRP, ACL, SNMPv3')),
            (t('Result', 'Résultat'), t('12 VLANs with a /24 per role, gateway switchover under 1 s in the lab', '12 VLAN avec un /24 par rôle, bascule de passerelle en moins d’1 s en lab'))], False),
        ("monitoring-stack", t('Operations · NOC', 'Exploitation · NOC'), SH["monitoring-stack"], [
            (t('Challenge', 'Enjeu'), t('Alerts arrived by email and nobody tracked them', 'Les alertes arrivaient par e-mail et personne ne les suivait')),
            (t('My role', 'Mon rôle'), t('NOC operations at Condor Electronics', 'Exploitation NOC chez Condor Electronics')),
            (t('Design', 'Conception'), t('Zabbix SNMPv3 polling, PRTG for WAN, 5 severity levels, GLPI webhooks', 'Collecte Zabbix SNMPv3, PRTG pour le WAN, 5 niveaux de sévérité, webhooks GLPI')),
            (t('Result', 'Résultat'), t('Every alert becomes a tracked ticket, opened and closed automatically', 'Chaque alerte devient un ticket suivi, ouvert et clôturé automatiquement'))], False),
    ]
    px_tabs = ''.join(f'<button type="button" role="tab" class="px-t{" on" if n == 0 else ""}" id="pxt-{pid}" aria-controls="pxp-{pid}" aria-selected="{"true" if n == 0 else "false"}"><span class="px-dom">{dom}</span><b>{t(*P[pid]["title"])}</b>{badge(pid)}<span class="px-bar"></span></button>' for n, (pid, dom, vis, sc, demo) in enumerate(PX))
    px_panels = ''.join(f"""<article class="px-p{' sd' if pid == 'sdwan' else ''}" role="tabpanel" id="pxp-{pid}" aria-labelledby="pxt-{pid}"{'' if n == 0 else ' hidden'}>
        <div class="px-vis">{vis}</div>
        <div class="px-body"><h3>{t(*P[pid]['title'])}</h3><span class="px-tags">{P[pid]['tagline']}</span>
          <dl class="ft-scope">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in sc)}</dl>
          <div class="ft-cta"><a class="btn primary" href="projects/{pid}.html">{t('Read the case study', 'Lire l’étude de cas')} {ico('arrow', 15)}</a>{f'<a class="btn" href="demo.html">{t("Launch the demo", "Lancer la démo")}</a>' if demo else ''}{'<a class="btn" href="labs/mpls-vrf.html">' + t('Lab guide', 'Guide de lab') + '</a>' if pid == 'mpls-l3vpn' else ''}</div></div>
      </article>""" for n, (pid, dom, vis, sc, demo) in enumerate(PX))
    projects = f"""
<section class="xb" id="featured">
  <div class="wrap">
    <div class="xhead reveal"><div><span class="xk">{t('Projects', 'Projets')}</span><h2 class="xh">{t('Five domains, five documented projects', 'Cinq domaines, cinq projets documentés')}</h2></div>
      <p>{t('From WAN and MPLS to cloud, campus and operations. Each one is labelled: deployed in a company, built in a lab, or an architecture design.', 'Du WAN et du MPLS au cloud, au campus et à l’exploitation. Chacun est étiqueté : déployé en entreprise, réalisé en lab, ou conception d’architecture.')}</p></div>
    <div class="px reveal" id="px">
      <div class="px-list" role="tablist" aria-label="{t('Projects', 'Projets')}">{px_tabs}</div>
      <div class="px-panels">{px_panels}</div>
    </div>
  </div>
</section>"""

    DOM = [("routing", t('Enterprise networking', 'Réseaux d’entreprise'), "Cisco · VLAN · STP · HSRP/VRRP · OSPF · BGP · MPLS L3VPN", ("projects/lan-optimization.html", t('LAN redesign', 'Refonte LAN'))),
           ("security", t('Network security', 'Sécurité réseau'), t('FortiGate · HA · IPS · ACL · segmentation · hardening', 'FortiGate · HA · IPS · ACL · segmentation · durcissement'), ("labs/fortigate-ha.html", t('FortiGate HA lab', 'Lab FortiGate HA'))),
           ("sdwan", t('WAN &amp; connectivity', 'WAN &amp; connectivité'), t('Fortinet SD-WAN · IPsec · GRE · SLA probes · dual ISP · MPLS VPN', 'SD-WAN Fortinet · IPsec · GRE · sondes SLA · double FAI · VPN MPLS'), ("projects/sdwan.html", t('SD-WAN migration', 'Migration SD-WAN'))),
           ("cloud", t('Hybrid cloud', 'Cloud hybride'), "Azure VPN Gateway · AWS Transit Gateway · Aviatrix", ("projects/hybrid-cloud.html", t('Hybrid cloud lab', 'Lab cloud hybride'))),
           ("ops", t('Monitoring &amp; operations', 'Supervision &amp; exploitation'), "Zabbix · PRTG · GLPI · OpManager · SNMPv3", ("projects/monitoring-stack.html", t('Monitoring stack', 'Chaîne de supervision'))),
           ("auto", t('Automation', 'Automatisation'), "Ansible · Bash · Linux · Windows Server", ("labs/ansible-network.html", t('Ansible lab', 'Lab Ansible'))),
           ("arch", t('Architecture &amp; project management', 'Architecture &amp; gestion de projet'), t('Migration planning · documentation · team leadership · MBA', 'Planification de migration · documentation · management d’équipe · MBA'), ("about.html#experience", t('Experience', 'Expérience'))),
           ("vlab", t('Virtual labs', 'Labs virtuels'), t('EVE-NG · 10 published lab guides', 'EVE-NG · 10 guides de lab publiés'), ("resources.html", t('Lab guides', 'Guides de lab')))]
    CM = {"routing": "org", "security": "shield_checkmark", "sdwan": "globe_shield", "cloud": "cloud", "ops": "data_trending", "auto": "arrow_clockwise_dashes_settings", "arch": "clipboard", "vlab": "laptop"}
    expert = f"""
<section class="xb alt-bg" id="expertise">
  <div class="wrap">
    <div class="xhead reveal"><div><span class="xk">{t('Technical expertise', 'Expertise technique')}</span><h2 class="xh">{t('Eight domains, each backed by evidence', 'Huit domaines, chacun appuyé par une preuve')}</h2></div>
      <p>{t('No skill bars: every domain links to a project, a lab or my experience.', 'Pas de barres de compétences : chaque domaine renvoie à un projet, un lab ou mon expérience.')}</p></div>
    <div class="dm-grid">{''.join(f'<div class="dm reveal"><span class="dm-i">{cico(CM[k], 34)}</span><h3>{ti}</h3><p>{tech}</p><a href="{h}">{lbl} {ico("arrow", 14)}</a></div>' for k, ti, tech, (h, lbl) in DOM)}</div>
  </div>
</section>"""

    CROWS = [
        (t('Degrees', 'Diplômes'), "book_open", [
            (t('2021 – 2023', '2021 – 2023'), t('Master’s in Networks &amp; Telecommunications', 'Master Réseaux &amp; Télécommunications'), t('ENIC-NARIC France: comparable to level 7', 'ENIC-NARIC France : comparable au niveau 7'), "deg"),
            (t('2024 – 2026', '2024 – 2026'), t('MBA, Management &amp; Project Management', 'MBA Management &amp; Gestion de projet'), t('Project management, leadership', 'Management de projet, leadership'), "deg")]),
        (t('Certifications', 'Certifications'), "trophy", [
            ("Aviatrix", "Multicloud Network Associate", t('Multicloud networking', 'Réseau multicloud'), "cert"),
            ("Huawei", "HCIA Cloud Computing", t('Cloud infrastructure', 'Infrastructure cloud'), "cert"),
            ("Huawei", "HCIA Routing &amp; Switching", t('Routing &amp; switching', 'Routage &amp; commutation'), "cert")]),
        (t('Training', 'Formations'), "checkmark_circle", [
            ("Cisco Networking Academy", "CCNP: Core Networking", t('Enterprise core', 'Cœur d’entreprise'), "done"),
            ("Cisco Networking Academy", "CCNA: SRWE", t('Switching, routing, wireless', 'Commutation, routage, sans-fil'), "done"),
            ("Cisco Networking Academy", "Network Defense · Network Security", t('Security fundamentals', 'Fondamentaux sécurité'), "done")]),
        (t('In preparation', 'En préparation'), "clock", [
            ("Cisco", "CCNP ENCOR (350-401)", t('Professional exam', 'Examen professionnel'), "prep"),
            ("Fortinet", "FCP · FortiGate", t('Professional exam', 'Examen professionnel'), "prep")]),
    ]
    STL = {"deg": t('Degree', 'Diplôme'), "cert": t('Certified', 'Certifié'), "done": t('Completed', 'Terminée'), "prep": t('In progress', 'En cours')}
    creds_h = f"""
<section class="xb alt-bg" id="certs">
  <div class="wrap">
    <div class="xhead reveal"><div><span class="xk">{t('Certifications &amp; education', 'Certifications &amp; formation')}</span><h2 class="xh">{t('A technical foundation, a project mindset', 'Un socle technique, un esprit projet')}</h2></div>
      <p>{t('Two degrees, three vendor certifications, Cisco academy training and two professional exams in progress.', 'Deux diplômes, trois certifications constructeur, des formations Cisco et deux examens professionnels en cours.')}</p></div>
    <div class="cq">{''.join(f"""
      <div class="cq-row reveal"><div class="cq-lbl"><span class="cq-ic">{cico(ic, 28)}</span><span><b>{g}</b><small>{len(items)}</small></span></div>
        <ul class="cq-cards">{''.join(f'<li class="cq-c"><span class="cq-k">{k}</span><b>{nm}</b><small>{sub}</small><span class="cq-s {st}">{STL[st]}</span></li>' for k, nm, sub, st in items)}</ul></div>""" for g, ic, items in CROWS)}
    </div>
  </div>
</section>"""

    def sl(id_, lbl, mn, mx, st, val, unit):
        return f'<label class="fo-s"><span class="fo-sl"><span>{lbl}</span><output id="{id_}Out">{val}{unit}</output></span><input type="range" id="{id_}" min="{mn}" max="{mx}" step="{st}" value="{val}"></label>'
    demo_h = f"""
<section class="mb fo-band" id="demo">
  <div class="wrap">
    <div class="xhead reveal"><div><span class="xk">{t('Interactive tool · SD-WAN failover calculator', 'Outil interactif · calculateur de bascule SD-WAN')}</span><h2 class="xh">{t('What happens when an ISP goes down?', 'Que se passe-t-il quand un opérateur tombe ?')}</h2></div>
      <p>{t('Tune the health check, choose a failure, and see how long users are affected, step by step, with the FortiOS configuration to reproduce it.', 'Réglez la sonde SLA, choisissez une panne et voyez combien de temps les utilisateurs sont impactés, étape par étape, avec la configuration FortiOS pour le reproduire.')}</p></div>
    <div class="fo reveal">
      <div class="fo-in">
        <h3><span>1</span>{t('Health-check settings', 'Réglages de la sonde SLA')}</h3>
        {sl('foInt', t('Probe interval', 'Intervalle des sondes'), 100, 2000, 100, 500, ' ms')}
        {sl('foFail', t('Lost probes before the link is declared dead', 'Sondes perdues avant de déclarer le lien mort'), 1, 10, 1, 3, '')}
        {sl('foRec', t('Good probes before failing back', 'Sondes OK avant le retour'), 1, 10, 1, 5, '')}
        {sl('foLat', t('Latency SLA threshold', 'Seuil de latence SLA'), 50, 300, 10, 100, ' ms')}
        {sl('foLoss', t('Packet-loss SLA threshold', 'Seuil de pertes SLA'), 1, 20, 1, 2, ' %')}
        <h3><span>2</span>{t('Failure scenario', 'Scénario de panne')}</h3>
        <div class="fo-sc" role="radiogroup" aria-label="{t('Failure scenario', 'Scénario de panne')}">
          <button type="button" class="on" data-sc="cut" role="radio" aria-checked="true"><b>{t('Link cut', 'Lien coupé')}</b><small>{t('ISP-1 stops answering', 'ISP-1 ne répond plus')}</small></button>
          <button type="button" data-sc="deg" role="radio" aria-checked="false"><b>{t('Degraded', 'Dégradé')}</b><small>{t('180 ms latency, 8 % loss', '180 ms de latence, 8 % de pertes')}</small></button>
          <button type="button" data-sc="brown" role="radio" aria-checked="false"><b>{t('Brownout', 'Micro-coupures')}</b><small>{t('3 % loss, 60 ms', '3 % de pertes, 60 ms')}</small></button>
        </div>
      </div>
      <div class="fo-out">
        <div class="fo-kpi">
          <div><small>{t('Detection', 'Détection')}</small><b id="foDet">{t('1.5 s', '1,5 s')}</b></div>
          <div><small>{t('Users affected', 'Impact utilisateurs')}</small><b id="foImp">{t('≈1.5 s', '≈1,5 s')}</b></div>
          <div><small>{t('Fail-back after recovery', 'Retour après rétablissement')}</small><b id="foBack">{t('2.5 s', '2,5 s')}</b></div>
        </div>
        <div class="fo-verdict" id="foVerdict"></div>
        <div class="fo-tl"><div class="fo-tl-h"><span>{t('Timeline', 'Chronologie')}</span><button type="button" id="foPlay">{t('▶ Replay', '▶ Rejouer')}</button></div>
          <div class="fo-track"><div class="fo-fill" id="foFill"></div></div>
          <ol class="fo-ev" id="foEv"></ol></div>
        <div class="fo-cmp"><span>{t('Same outage with static routes + tracking', 'Même panne avec routes statiques + tracking')}</span><b>3–5 min</b><small>{t('measured before the SD-WAN migration', 'mesuré avant la migration SD-WAN')}</small></div>
        <div class="code fo-code"><div class="ch"><span>FortiOS 7.x · {t('generated config', 'config générée')}</span><button type="button">copy</button></div><pre id="foCfg"></pre></div>
        <a class="fo-more" href="demo.html">{t('Open the full topology simulator', 'Ouvrir le simulateur de topologie complet')} {ico('arrow', 15)}</a>
      </div>
    </div>
  </div>
</section>"""

    SVM = {"routing": "shield_checkmark", "security": "lock_shield", "sdwan": "globe_shield", "cloud": "cloud", "ops": "data_trending"}
    consult = f"""
<section class="xb" id="services">
  <div class="wrap cs">
    <div class="reveal"><span class="xk">{t('Consulting', 'Conseil')}</span><h2 class="xh">{t('Engineering services', 'Mes domaines d’intervention')}</h2>
      <p class="cs-p">{t('Through my company <b>98K Solutions</b>, I take on network and security assignments across France.', 'Via ma structure <b>98K Solutions</b>, j’interviens sur des missions réseau et sécurité en France.')}</p>
      <a class="qs-a" href="services.html">{t('How I work with clients', 'Ma méthode d’intervention')} {ico('arrow', 16)}</a></div>
    <ul class="cs-list">{''.join(f'<li class="reveal"><span class="sv-i ci-t">{cico(SVM[k], 28)}</span><span><b>{ti}</b><small>{de}</small></span></li>' for k, ti, de in [("routing", t('Network &amp; security audit', 'Audit réseau &amp; sécurité'), t('A prioritised list of what to fix first.', 'Une liste priorisée de ce qu’il faut corriger en premier.'))] + SV)}</ul>
  </div>
</section>"""

    contact_h = f"""
<section class="cta-band" id="contact-cta">
  <div class="wrap cta-inner reveal">
    <div><h2>{t('Have an opportunity or infrastructure project in mind?', 'Une opportunité ou un projet d’infrastructure ?')}</h2>
      <p>{t('Open to network engineering roles, security projects and consulting assignments across France. I usually reply within one business day.', 'Ouvert aux postes en ingénierie réseau, aux projets sécurité et aux missions de conseil en France. Réponse en général sous un jour ouvré.')}</p>
      <p class="cta-mail"><a href="mailto:{EMAIL}">{EMAIL}</a> · Paris, France</p></div>
    <div class="cta"><a class="btn white lg" href="contact.html">{t('Send a message', 'Envoyer un message')}</a><a class="btn ghost lg" href="{LINKEDIN}" target="_blank" rel="noopener">{t('Connect on LinkedIn', 'Me suivre sur LinkedIn')}</a></div>
  </div>
</section>"""

    # ───────── "explore more" band (homepage) ─────────
    EXPL = [("about.html", "user", t('About &amp; experience', 'Parcours &amp; expérience'), t('Career, expertise, certifications and education.', 'Parcours, expertise, certifications et diplômes.')),
            ("resources.html", "lab", t('Guides &amp; case studies', 'Guides &amp; études de cas'), t(f'{len(PROJECTS)} case studies and {len(LABS)} EVE-NG lab guides.', f'{len(PROJECTS)} études de cas et {len(LABS)} guides de lab EVE-NG.')),
            ("demo.html", "sdwan", t('Live SD-WAN demo', 'Démo SD-WAN'), t('Cut a link and watch the failover happen.', 'Coupez un lien et regardez la bascule.')),
            ("tools.html", "tool", t('Network toolkit', 'Outils réseau'), t('Subnet, IPv6, VLSM and IPsec MSS calculators.', 'Calculateurs sous-réseau, IPv6, VLSM et MSS IPsec.'))]
    explore = f"""
<section class="band alt" id="explore">
  <div class="wrap">
    <div class="band-head reveal"><div><span class="kicker">{t('More details', 'En détail')}</span><h2>{t('Want the full picture?', 'Envie d’en savoir plus ?')}</h2></div></div>
    <div class="ex-grid">{''.join(f'<a class="ex reveal" href="{h}"><span class="ex-ico">{ico(i, 22)}</span><b>{ti}</b><span>{de}</span><span class="link-arrow">{t("See details", "Voir le détail")} {ico("arrow", 15)}</span></a>' for h, i, ti, de in EXPL)}</div>
  </div>
</section>"""

    def head(kicker, title, summary):
        return f"""
<section class="doc-band page-band" id="top">
  <div class="wrap">
    <div class="crumbs"><a class="back-btn" href="index.html">← {t('Back to home', 'Retour à l’accueil')}</a><a href="index.html">{t('Home', 'Accueil')}</a><span class="sep">/</span>{title}</div>
    <div class="doc-hero"><div class="kicker">{kicker}</div><h1>{title}</h1><p class="sum">{summary}</p></div>
  </div>
</section>"""

    def strip_head(sec):   # drop a section's own heading block when the page header already says it
        return re.sub(r'<div class="band-head reveal">.*?</div>\n    </div>', '', sec, count=1, flags=re.S)

    js_home = f'<script src="{root}assets/js/home.js?v={VER}" defer></script>'
    js_topo = f'<script src="{root}assets/js/topology.js?v={VER}" defer></script>'
    if page == "about":
        about_p = about.replace('<section class="band" id="about">', '<section class="band" id="about" style="padding-top:56px">')
        creds_p = creds.replace('class="band" id="certs"', 'class="band alt" id="certs"')
        exp_p = expertise.replace('class="band alt" id="expertise"', 'class="band" id="expertise"').replace('    </div>\n  </div>\n</section>', '    </div>\n    ' + PROCESS + '\n  </div>\n</section>', 1)
        body = head(t('About', 'À propos'), t('About &amp; experience', 'Parcours &amp; expérience'),
                    t('Career path, expertise by domain, certifications and education.', 'Parcours, expertise par domaine, certifications et diplômes.')) + about_p + marquee + exp_p + creds_p + cta
        return layout(lang, "about.html", t("About · Tarek Medjoub | Network & Security Engineer", "À propos · Tarek Medjoub | Ingénieur Réseaux & Sécurité"),
                      t("Experience, expertise, certifications and education of Tarek Medjoub, Network & Security Engineer.", "Expérience, expertise, certifications et formation de Tarek Medjoub, ingénieur Réseaux & Sécurité."),
                      body, extra_js=js_home)
    if page == "resources":
        res_p = strip_head(resources).replace('class="band alt" id="resources"', 'class="band" id="resources" style="padding-top:48px"').replace('<div class="res-grid" id="resGrid">', '<div class="res-grid" id="resGrid" data-all>')
        body = head(t('Resource center', 'Centre de ressources'), t('Guides, case studies and tools', 'Guides, études de cas et outils'),
                    t('Everything I publish, in one place. Lab guides cover topology, configs, verification and break/fix exercises.', 'Tout ce que je publie, au même endroit. Les guides de lab couvrent topologie, configurations, vérifications et exercices de panne.')) + res_p + cta
        return layout(lang, "resources.html", t("Resources · Tarek MEDJOUB", "Ressources · Tarek MEDJOUB"),
                      t("Case studies, EVE-NG lab guides and free network tools.", "Études de cas, guides de lab EVE-NG et outils réseau gratuits."), body, extra_js=js_home)
    if page == "demo":
        d = demo.replace(' hidden aria-label=', ' aria-label=')
        d = re.sub(r'<span class="kicker">[^<]*</span>\s*<h2>.*?</h2>', '', d, count=1, flags=re.S)
        d = re.sub(r'<button class="demo-teaser.*?</button>', '', d, count=1, flags=re.S)
        d = re.sub(r'<button class="btn primary lg" type="button" id="demoLaunch".*?</button>', '', d, count=1, flags=re.S)
        body = head(t('Live demo', 'Démo interactive'), t('SD-WAN failover in action', 'Bascule SD-WAN en direct'),
                    t('A simulated network you can break: cut a link and watch traffic move to the backup path.', 'Un réseau simulé que vous pouvez casser : coupez un lien et regardez le trafic basculer.')) + d + cta
        return layout(lang, "demo.html", t("Live SD-WAN demo · Tarek MEDJOUB", "Démo SD-WAN · Tarek MEDJOUB"),
                      t("Interactive SD-WAN and hybrid cloud failover simulation.", "Simulation interactive de bascule SD-WAN et cloud hybride."), body, extra_js=js_topo + js_home)
    if page == "contact":
        body = head("Contact", t('Have an opportunity or a project in mind?', 'Une opportunité ou un projet en tête ?'),
                    t('Network engineering roles, security projects or consulting assignments across France. I usually reply within one business day.', 'Postes en ingénierie réseau, projets sécurité ou missions de conseil en France. Réponse en général sous un jour ouvré.')) + re.sub(r'<span class="kicker">Contact</span>\s*<h2>.*?</h2>\s*<p class="lead">.*?</p>', '', contact, count=1, flags=re.S).replace('<section class="band" id="contact">', '<section class="band" id="contact" style="padding-top:56px">')
        return layout(lang, "contact.html", t("Contact · Tarek MEDJOUB", "Contact · Tarek MEDJOUB"),
                      t("Contact Tarek Medjoub: email, LinkedIn or the contact form.", "Contacter Tarek Medjoub : email, LinkedIn ou formulaire."), body, extra_js=js_home)

    if page == "services":
        body = head(t('Consulting', 'Conseil'), t('Engineering services &amp; method', 'Services &amp; méthode'),
                    t('Independent network and security assignments through 98K Solutions: audits, firewall reviews, SD-WAN, MPLS and cloud connectivity.', 'Missions réseau et sécurité en indépendant via 98K Solutions : audits, revues de pare-feu, SD-WAN, MPLS et connectivité cloud.')) + problem + svc2 + method + contact_h
        return layout(lang, "services.html", t("Services · Tarek Medjoub | Network & Security Engineer", "Services · Tarek Medjoub | Ingénieur Réseaux & Sécurité"),
                      t("Network and security consulting in France: audits, firewall reviews, SD-WAN, MPLS and hybrid cloud connectivity.", "Conseil réseau et sécurité en France : audits, revues pare-feu, SD-WAN, MPLS et connectivité cloud hybride."), body, extra_js=js_home)
    body = hero + platforms + projects + experience + expert + creds_h + demo_h + consult + contact_h
    jsonld = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Tarek Medjoub","jobTitle":"%s",
"email":"mailto:%s","url":"%s","address":{"@type":"PostalAddress","addressLocality":"Paris","addressCountry":"FR"},
"sameAs":["%s"],"knowsLanguage":["fr","en"],
"knowsAbout":["Fortinet SD-WAN","MPLS L3VPN","FortiGate","BGP","OSPF","IPsec VPN","Azure VPN Gateway","AWS Transit Gateway","Zabbix","PRTG","Network security"]}
</script>""" % (t("Network & Security Engineer", "Ingénieur Réseaux & Sécurité"), EMAIL, SITE, LINKEDIN)
    return layout(
        lang, "index.html",
        t("Tarek Medjoub | Network & Security Engineer in Paris", "Tarek Medjoub | Ingénieur Réseaux & Sécurité à Paris"),
        t("Network & Security Engineer and infrastructure project lead in Paris: Fortinet SD-WAN, MPLS VPN, BGP/OSPF, IPsec and hybrid cloud connectivity.",
          "Ingénieur Réseaux & Sécurité et chef de projet infrastructure à Paris : SD-WAN Fortinet, VPN MPLS, BGP/OSPF, IPsec et connectivité cloud hybride."),
        body, home=True, jsonld=jsonld,
        extra_js=js_home)

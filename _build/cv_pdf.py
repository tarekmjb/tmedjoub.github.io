"""Builds the two PDF CVs in assets/ (needs Microsoft Edge or Google Chrome).
Usage:  python cv_pdf.py [output_dir]      (default: ../assets)
Edit the texts below, then run it again. build.py does not touch the PDFs."""
import html, os, pathlib, subprocess, sys, tempfile

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent / ".." / "assets").resolve()
CONTACT = "Paris, France | 07 46 50 36 73 | tarek.medjoub@outlook.fr | linkedin.com/in/tarek-medjoub | tarekmjb.github.io/tmedjoub.github.io"

EN = dict(
    lang="en", file="CV_Tarek_MEDJOUB_EN.pdf", title="Tarek Medjoub - Resume",
    role="Network & Security Engineer | Fortinet SD-WAN | Cisco | Azure & AWS Hybrid Cloud",
    heads=("Professional summary", "Technical skills", "Professional experience", "Key projects", "Education", "Certifications & training", "Languages"),
    colon=":",
    summary="Network and security engineer with three years of hands-on work on multisite networks. At Condor Electronics I led a team of six and moved our intersite links to Fortinet SD-WAN, which made the sites far more resilient. My day-to-day is Cisco routing and switching (OSPF, BGP, VLANs) and FortiGate security, and I now also connect on-prem networks to Azure and AWS over IPsec and BGP. I hold a Master's in Networks & Telecommunications and an MBA in Project Management, so I can run the project as well as the configs.",
    skills=[
        ("Routing & Switching", "Cisco IOS / IOS-XE, OSPF (multi-area), BGP, EIGRP, static routing, PBR, VLAN / 802.1Q, inter-VLAN routing, STP / RSTP / MSTP, EtherChannel / LACP, HSRP / VRRP, BFD, IPv4 / IPv6 subnetting, VLSM"),
        ("Network Security", "Fortinet FortiGate, FortiManager, FortiAnalyzer, firewall policy review, zones and DMZ, IPS profiles, ACLs, network segmentation, device hardening, SNMPv3"),
        ("SD-WAN & VPN", "Fortinet SD-WAN, SLA-based path steering, dual-ISP failover, hub-and-spoke design, IPsec site-to-site VPN (IKEv2, AES-256, route-based VTI), SSL VPN"),
        ("Cloud Networking", "Microsoft Azure (VPN Gateway), AWS (Transit Gateway), Aviatrix, BGP over IPsec, route filtering, hybrid cloud connectivity"),
        ("Monitoring & ITSM", "Zabbix, PRTG, ManageEngine OpManager, GLPI, NOC dashboards, alerting and incident ticketing"),
        ("Automation & Tools", "Ansible, EVE-NG, Wireshark, Windows Server, Linux"),
        ("Vendors", "Cisco, Fortinet, Huawei, Ubiquiti"),
    ],
    jobs=[
        ("Network & Security Engineer (Independent Consultant)", "Self-employed | France | 2026 – Present", [
            "Audit switching, routing and firewall configurations against best practices and deliver prioritised findings.",
            "Review FortiGate rule bases, zones, DMZ and IPS profiles to tighten security policy and reduce exposure.",
            "Assess IPsec and SSL VPN architectures, SD-WAN SLA rules and dual-ISP failover designs.",
            "Review site-to-cloud VPN connectivity to Azure and AWS, including BGP route propagation, filtering and monitoring.",
            "Validate proposed designs in EVE-NG and deliver clear technical documentation at the end of each engagement."]),
        ("Assistant Network & Security Project Manager", "SGHP | France | Internship | 2026", [
            "Supported the migration of on-premises infrastructure to the cloud."]),
        ("Team Leader & Network Security Project Lead", "Condor Electronics | Algeria | 2023 – 2025", [
            "Led a team of 4 technicians and 2 engineers supporting a multisite industrial network.",
            "Migrated intersite links to Fortinet SD-WAN with a Ubiquiti backup path, improving resilience between sites.",
            "Audited VLAN, ACL and OSPF configurations and corrected issues across sites.",
            "Handled network monitoring alerts in Zabbix and PRTG and managed incidents through GLPI tickets."]),
        ("Network Engineer Intern", "3K Solutions | Algeria | 2023", [
            "Configured Cisco devices: IP addressing, VLANs and static routing.",
            "Performed connectivity testing and troubleshooting."]),
    ],
    projects=[
        ("SD-WAN Enterprise Migration (Fortinet, SD-WAN, IPsec, BGP, OSPF)", [
            "Designed a migration of a 4-site enterprise from MPLS and static routes to a hub-and-spoke Fortinet SD-WAN with 2 ISPs per site, IPsec IKEv2 / AES-256 and BGP/OSPF.",
            "Validated the design in EVE-NG before cutover; reduced failover time in the lab from 3–5 minutes to about 1.5 seconds."]),
        ("Hybrid Cloud Architecture (FortiGate, Azure, AWS, BGP)", [
            "Lab project: connected an on-premises FortiGate to Azure VPN Gateway and AWS Transit Gateway using route-based IPsec and 3 BGP peers, with zero static routes to the cloud.",
            "Applied strict prefix filtering and centralised monitoring in PRTG."]),
        ("LAN Architecture Optimisation (VLAN, OSPF, HSRP, ACL)", [
            "Architecture design validated in an EVE-NG lab: from a flat /16 network of 800+ hosts in one broadcast domain to a 3-tier core / distribution / access design using VLAN segmentation, OSPF, HSRP gateways, ACLs and SNMPv3."]),
        ("Monitoring & Alerting Stack (Zabbix, PRTG, GLPI)", [
            "Built Zabbix SNMPv3 polling with severity-based triggers, automatic GLPI ticket creation and NOC dashboards so every alert becomes a tracked incident."]),
    ],
    education=[("MBA, Management & Project Management", "2024 – 2026", ""),
               ("Master's Degree, Networks & Telecommunications", "2021 – 2023", "Recognised by ENIC-NARIC France as comparable to level 7 (Master's level)")],
    certs=["Aviatrix Multicloud Network Associate",
           "Huawei HCIA – Cloud Computing; Huawei HCIA – Routing & Switching",
           "Cisco Networking Academy – CCNP Enterprise: Core Networking; CCNA: Switching, Routing and Wireless Essentials (SRWE)",
           "Cisco Networking Academy – Network Defense; Network Security",
           "In progress: Fortinet FCP"],
    languages="French – Fluent | English – Fluent",
)

FR = dict(
    lang="fr", file="CV_Tarek_MEDJOUB.pdf", title="Tarek Medjoub - CV",
    role="Ingénieur Réseaux & Sécurité | SD-WAN Fortinet | Cisco | Cloud hybride Azure & AWS",
    heads=("Profil", "Compétences techniques", "Expérience professionnelle", "Projets clés", "Formation", "Certifications & formations", "Langues"),
    colon=" :",
    summary="Ingénieur réseaux et sécurité avec trois ans d'expérience terrain sur des réseaux multisites. Chez Condor Electronics, j'ai encadré une équipe de six personnes et migré les liaisons intersites vers le SD-WAN Fortinet, ce qui a nettement renforcé la résilience des sites. Au quotidien, je travaille sur le routage et la commutation Cisco (OSPF, BGP, VLAN) et la sécurité FortiGate, et je connecte aujourd'hui des réseaux on-premise à Azure et AWS via IPsec et BGP. Titulaire d'un Master Réseaux & Télécommunications et d'un MBA en management de projet, je sais piloter un projet autant que configurer les équipements.",
    skills=[
        ("Routage & commutation", "Cisco IOS / IOS-XE, OSPF (multi-aires), BGP, EIGRP, routage statique, PBR, VLAN / 802.1Q, routage inter-VLAN, STP / RSTP / MSTP, EtherChannel / LACP, HSRP / VRRP, BFD, adressage IPv4 / IPv6, VLSM"),
        ("Sécurité réseau", "Fortinet FortiGate, FortiManager, FortiAnalyzer, revue de politiques de pare-feu, zones et DMZ, profils IPS, ACL, segmentation réseau, durcissement des équipements, SNMPv3"),
        ("SD-WAN & VPN", "SD-WAN Fortinet, routage par SLA, bascule double FAI, architecture hub-and-spoke, VPN IPsec site à site (IKEv2, AES-256, VTI), VPN SSL"),
        ("Réseau cloud", "Microsoft Azure (VPN Gateway), AWS (Transit Gateway), Aviatrix, BGP sur IPsec, filtrage de routes, connectivité cloud hybride"),
        ("Supervision & ITSM", "Zabbix, PRTG, ManageEngine OpManager, GLPI, tableaux de bord NOC, alerting et gestion des incidents"),
        ("Automatisation & outils", "Ansible, EVE-NG, Wireshark, Windows Server, Linux"),
        ("Constructeurs", "Cisco, Fortinet, Huawei, Ubiquiti"),
    ],
    jobs=[
        ("Ingénieur Réseaux & Sécurité (consultant indépendant)", "Indépendant | France | 2026 – aujourd'hui", [
            "Audit des configurations de commutation, de routage et de pare-feu selon les bonnes pratiques, avec recommandations priorisées.",
            "Revue des politiques FortiGate (zones, DMZ, profils IPS) pour renforcer la sécurité et réduire la surface d'exposition.",
            "Évaluation des architectures VPN IPsec et SSL, des règles SLA SD-WAN et des designs de bascule double FAI.",
            "Revue de la connectivité VPN site-cloud vers Azure et AWS : propagation BGP, filtrage et supervision.",
            "Validation des designs dans EVE-NG et remise d'une documentation technique claire à chaque mission."]),
        ("Assistant Chef de Projet Réseaux & Sécurité", "SGHP | France | Stage | 2026", [
            "Participation à la migration d'une infrastructure on-premise vers le cloud."]),
        ("Chef d'équipe & Responsable de projet Sécurité Réseau", "Condor Electronics | Algérie | 2023 – 2025", [
            "Encadrement d'une équipe de 4 techniciens et 2 ingénieurs sur un réseau industriel multisite.",
            "Migration des liaisons intersites vers le SD-WAN Fortinet avec lien de secours Ubiquiti, pour une meilleure résilience entre sites.",
            "Audit et correction des configurations VLAN, ACL et OSPF sur l'ensemble des sites.",
            "Traitement des alertes de supervision Zabbix et PRTG et gestion des incidents via GLPI."]),
        ("Stagiaire Ingénieur Réseaux", "3K Solutions | Algérie | 2023", [
            "Configuration d'équipements Cisco : adressage IP, VLAN et routage statique.",
            "Tests de connectivité et dépannage."]),
    ],
    projects=[
        ("Migration SD-WAN d'entreprise (Fortinet, SD-WAN, IPsec, BGP, OSPF)", [
            "Conception de la migration d'une entreprise de 4 sites, de MPLS et routes statiques vers un SD-WAN Fortinet hub-and-spoke : 2 FAI par site, IPsec IKEv2 / AES-256 et BGP/OSPF.",
            "Validation dans EVE-NG avant bascule ; temps de basculement réduit en lab de 3–5 minutes à environ 1,5 seconde."]),
        ("Architecture cloud hybride (FortiGate, Azure, AWS, BGP)", [
            "Projet de lab : connexion d'un FortiGate on-premise à Azure VPN Gateway et AWS Transit Gateway via IPsec et 3 sessions BGP, sans aucune route statique vers le cloud.",
            "Filtrage strict des préfixes et supervision centralisée dans PRTG."]),
        ("Optimisation d'architecture LAN (VLAN, OSPF, HSRP, ACL)", [
            "Conception d'architecture validée en lab EVE-NG : passage d'un réseau plat en /16 (plus de 800 hôtes dans un seul domaine de broadcast) à une architecture 3 niveaux cœur / distribution / accès : segmentation VLAN, OSPF, passerelles HSRP, ACL et SNMPv3."]),
        ("Supervision & alerting (Zabbix, PRTG, GLPI)", [
            "Mise en place de la collecte SNMPv3 sous Zabbix, de déclencheurs par niveau de gravité, de la création automatique de tickets GLPI et de tableaux de bord NOC : chaque alerte devient un incident suivi."]),
    ],
    education=[("MBA Management & Gestion de projet", "2024 – 2026", ""),
               ("Master Réseaux & Télécommunications", "2021 – 2023", "Reconnu par ENIC-NARIC France comme comparable au niveau 7 (niveau Master)")],
    certs=["Aviatrix Multicloud Network Associate",
           "Huawei HCIA – Cloud Computing ; Huawei HCIA – Routing & Switching",
           "Cisco Networking Academy – CCNP Enterprise : Core Networking ; CCNA : Switching, Routing and Wireless Essentials (SRWE)",
           "Cisco Networking Academy – Network Defense ; Network Security",
           "En cours : Fortinet FCP"],
    languages="Français – courant | Anglais – courant",
)

CSS = """
@page{size:A4;margin:14mm 15mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font:10pt/1.35 "Liberation Sans",Arial,Helvetica,sans-serif;color:#111}
h1{font-size:20pt;line-height:1.25;letter-spacing:.3pt;text-transform:uppercase}
.role{font-size:11pt;font-weight:700;margin-top:1pt}
.ct{font-size:9.5pt;line-height:1.3;margin-top:2pt}
h2{font-size:11pt;line-height:1.3;text-transform:uppercase;border-bottom:1px solid #333;margin:9pt 0 5pt;padding-bottom:3pt;break-after:avoid}
h3{font-size:10pt;margin-top:4pt;break-after:avoid}
.o{font-style:italic;break-after:avoid}
ul{padding-left:16px}
li{break-inside:avoid;margin-bottom:.4pt}
"""


def page(c):
    e = lambda s: html.escape(s, quote=False)
    ul = lambda items: "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    h = [f"<h2>{e(x)}</h2>" for x in c["heads"]]
    jobs = "".join(f'<h3>{e(t)}</h3><p class="o">{e(o)}</p>{ul(map(e, b))}' for t, o, b in c["jobs"])
    projects = "".join(f"<h3>{e(t)}</h3>{ul(map(e, b))}" for t, b in c["projects"])
    edu = "".join(f'<h3>{e(t)}</h3><p class="o">{d}</p>' + (f"<p>{e(n)}</p>" if n else "") for t, d, n in c["education"])
    skills = ul(f"<strong>{e(k)}{c['colon']}</strong> {e(v)}" for k, v in c["skills"])
    return (f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><title>{e(c["title"])}</title><style>{CSS}</style></head><body>'
            f'<h1>Tarek Medjoub</h1><p class="role">{e(c["role"])}</p><p class="ct">{e(CONTACT)}</p>'
            f'{h[0]}<p>{e(c["summary"])}</p>{h[1]}{skills}{h[2]}{jobs}{h[3]}{projects}{h[4]}{edu}{h[5]}{ul(map(e, c["certs"]))}{h[6]}<p>{e(c["languages"])}</p></body></html>')


def browser():
    env = os.environ
    for base in (env.get("ProgramFiles(x86)"), env.get("ProgramFiles"), env.get("LOCALAPPDATA")):
        for rel in (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe"):
            if base and os.path.exists(os.path.join(base, rel)):
                return os.path.join(base, rel)
    sys.exit("Microsoft Edge or Google Chrome is required to build the PDFs.")


if __name__ == "__main__":
    exe = browser()
    OUT.mkdir(parents=True, exist_ok=True)
    for c in (FR, EN):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            src, new = pathlib.Path(tmp, "cv.html"), pathlib.Path(tmp, "cv.pdf")
            src.write_text(page(c), encoding="utf-8")
            subprocess.run([exe, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={pathlib.Path(tmp, 'profile')}",
                            "--no-pdf-header-footer", f"--print-to-pdf={new}", src.as_uri()], check=True, timeout=60, capture_output=True)
            data = new.read_bytes()
            if not data.startswith(b"%PDF"):
                sys.exit(f"{c['file']}: the browser did not produce a PDF")
            (OUT / c["file"]).write_bytes(data)
            print("built", OUT / c["file"], len(data), "bytes")

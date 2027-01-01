"""Builds the two PDF CVs in assets/ (needs Microsoft Edge or Google Chrome).
Usage:  python cv_pdf.py [output_dir]      (default: ../assets)
Edit the texts below, then run it again. build.py does not touch the PDFs."""
import html, os, pathlib, subprocess, sys, tempfile

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent / ".." / "assets").resolve()


def cv(t):
    """CV content. Titles, dates and employers must match parcours_data.py (website).
    The date of the move from NOC engineer to project manager at Condor is not known, so both roles sit under one period."""
    return dict(
        role=t("Network & Security Engineer", "Ingénieur Réseaux & Sécurité"),
        contact=[t("Île-de-France, France – +33 7 46 50 36 73", "Île-de-France – 07 46 50 36 73") + " – tarek.medjoub@outlook.fr",
                 "linkedin.com/in/tarek-medjoub – tarekmjb.github.io/tmedjoub.github.io"],
        profile=t("Network and security engineer, available for freelance assignments in France. I connect company sites, secure their networks and plan for link failures: Fortinet SD-WAN, FortiGate, Cisco, VPN and connections to Azure and AWS. I also bring experience in network operations (NOC), team leadership and project management.",
                  "Ingénieur réseaux et sécurité, disponible pour des missions freelance en France. Je relie les sites des entreprises, je sécurise leurs réseaux et je prépare les pannes de liaison : SD-WAN Fortinet, FortiGate, Cisco, VPN et connexions vers Azure et AWS. J’ai aussi l’expérience de l’exploitation (NOC), de l’encadrement d’équipe et de la gestion de projet."),
        jobs=[
            (t("Aug. 2026 - Present", "Août 2026 - aujourd’hui"), t("Network & Security Engineer (independent)", "Ingénieur réseaux et sécurité (indépendant)"), "98K Solutions", "France", [(None, [
                t("Audit of switching, routing, firewall and VPN configurations", "Audit des configurations de commutation, de routage, de pare-feu et de VPN"),
                t("Prioritised recommendations: what to fix first, and why", "Recommandations classées par priorité : quoi corriger en premier, et pourquoi"),
                t("Review of FortiGate security policies (rules, zones, DMZ, IPS profiles)", "Revue des politiques de sécurité FortiGate (règles, zones, DMZ, profils IPS)"),
                t("Assessment of IPsec and SSL VPNs, SD-WAN rules and dual-ISP failover", "Évaluation des VPN IPsec et SSL, des règles SD-WAN et de la bascule entre deux opérateurs"),
                t("Review of VPN connectivity to Azure and AWS (BGP, route filtering, monitoring)", "Revue des connexions VPN vers Azure et AWS (BGP, filtrage de routes, supervision)"),
                t("Testing of new configurations before deployment, documentation and report for each assignment", "Test des nouvelles configurations avant déploiement, documentation et compte rendu par mission")])]),
            (t("Mar. 2026 - Sept. 2026", "Mars 2026 - sept. 2026"), t("Assistant Network & Security Project Manager (internship)", "Assistant chef de projet réseaux et sécurité (stage)"), "SGHP", "France", [(None, [
                t("Support for the migration of on-site infrastructure to Microsoft Azure", "Accompagnement de la migration d’une infrastructure sur site vers Microsoft Azure"),
                t("Inventory of existing systems, firewall and access rules, testing after migration", "Inventaire de l’existant, règles de pare-feu et d’accès, tests après migration"),
                t("Level 2 and level 3 support", "Support de niveaux 2 et 3"),
                t("Tracking of schedule, actions and risks; project documentation and meeting minutes", "Suivi du planning, des actions et des risques ; documentation et comptes rendus de réunion")])]),
            (t("Oct. 2023 - Sept. 2025", "Oct. 2023 - sept. 2025"), t("NOC Engineer, then Network & Security Project Manager", "Ingénieur NOC, puis chef de projet réseaux et sécurité"), "Condor Electronics", t("Algeria", "Algérie"), [
                (t("Network & Security Project Manager, team leader", "Chef de projet réseaux et sécurité, chef d’équipe"), [
                    t("Management of 4 technicians and 2 engineers on a multi-site industrial network", "Encadrement de 4 techniciens et 2 ingénieurs sur un réseau industriel multisite"),
                    t("Migration of 4 sites from MPLS to Fortinet SD-WAN, with Ubiquiti backup links", "Migration de 4 sites du MPLS vers le SD-WAN Fortinet, avec liens de secours Ubiquiti"),
                    t("Failover cut from 3–5 minutes to about 1.5 seconds, measured in the lab before deployment", "Bascule réduite de 3 à 5 minutes à environ 1,5 seconde, mesurée en laboratoire avant déploiement"),
                    t("Audit and correction of VLAN, ACL and OSPF configurations on all sites", "Audit et correction des configurations VLAN, ACL et OSPF sur l’ensemble des sites"),
                    t("Coordination of internet providers; procedures and training for the NOC team", "Coordination des opérateurs ; procédures et formation de l’équipe NOC")]),
                (t("NOC Engineer", "Ingénieur NOC"), [
                    t("Daily monitoring of links, firewalls, switches and servers with Zabbix and PRTG", "Supervision quotidienne des liaisons, pare-feu, switches et serveurs avec Zabbix et PRTG"),
                    t("Incident diagnosis and resolution, escalation to internet providers", "Diagnostic et résolution des incidents, escalade auprès des opérateurs"),
                    t("Creation and tracking of GLPI tickets until closure", "Création et suivi des tickets GLPI jusqu’à leur clôture")])]),
            (t("Feb. 2023 - June 2023", "Févr. 2023 - juin 2023"), t("Network Engineer (internship)", "Ingénieur réseau (stage)"), "3K Solutions", t("Algeria", "Algérie"), [(None, [
                t("Installation of switches and routers, cabling and patch panels, on-site work for customers", "Installation de switches et de routeurs, câblage et baies de brassage, interventions chez les clients"),
                t("Configuration of Cisco equipment: IP addressing, VLANs, static routing, ACLs and SSH access", "Configuration d’équipements Cisco : adressage IP, VLAN, routage statique, ACL et accès SSH"),
                t("Wi-Fi configuration, connectivity testing and troubleshooting", "Configuration du Wi-Fi, tests de connectivité et dépannage"),
                t("Network diagrams and documentation", "Schémas et documentation réseau")])]),
        ],
        skills=[
            (t("Networks", "Réseaux"), "TCP/IP, LAN, WAN, VLAN 802.1Q, IPv4 / IPv6, VLSM"),
            (t("Routing", "Routage"), t("OSPF, BGP, EIGRP, static routing, PBR, MPLS L3VPN (basics)", "OSPF, BGP, EIGRP, routage statique, PBR, MPLS L3VPN (notions)")),
            (t("Switching and high availability", "Commutation et haute disponibilité"), "STP / RSTP / MSTP, EtherChannel / LACP, HSRP / VRRP, BFD"),
            (t("Security", "Sécurité"), t("FortiGate, FortiManager, FortiAnalyzer, firewall policies, DMZ, IDS / IPS, ACL, segmentation, hardening", "FortiGate, FortiManager, FortiAnalyzer, politiques de pare-feu, DMZ, IDS / IPS, ACL, segmentation, durcissement")),
            (t("SD-WAN and VPN", "SD-WAN et VPN"), t("Fortinet SD-WAN, IPsec IKEv1 / IKEv2, SSL VPN, GRE", "SD-WAN Fortinet, IPsec IKEv1 / IKEv2, VPN SSL, GRE")),
            (t("Monitoring and incidents", "Supervision et incidents"), t("Zabbix, PRTG, ManageEngine OpManager, SNMPv3, GLPI, NOC dashboards", "Zabbix, PRTG, ManageEngine OpManager, SNMPv3, GLPI, tableaux de bord NOC")),
            ("Cloud", "Microsoft Azure (VPN Gateway), AWS (Transit Gateway), Aviatrix"),
            (t("Systems", "Systèmes"), "Windows Server (AD, DNS, DHCP, GPO), Linux"),
            (t("Automation and tools", "Automatisation et outils"), "Ansible, Bash, Wireshark, EVE-NG"),
            (t("Network equipment", "Équipements réseau"), "Cisco IOS / IOS-XE, Fortinet, Huawei, Ubiquiti"),
        ],
        projects=[
            (t("Fortinet SD-WAN migration – Condor Electronics", "Migration SD-WAN Fortinet – Condor Electronics"), [
                t("Replacement of MPLS and static routes on 4 sites (head office and 3 branches)", "Remplacement du MPLS et des routes statiques sur 4 sites (siège et 3 agences)"),
                t("Two internet providers per site with automatic failover, encrypted links between all sites (IPsec, BGP / OSPF)", "Deux opérateurs internet par site avec bascule automatique, liaisons chiffrées entre tous les sites (IPsec, BGP / OSPF)"),
                t("Central management with FortiManager, central logs with FortiAnalyzer", "Gestion centralisée avec FortiManager, journaux centralisés avec FortiAnalyzer")]),
            (t("Network monitoring and incident handling – Condor Electronics", "Supervision réseau et traitement des incidents – Condor Electronics"), [
                t("SNMPv3 monitoring with Zabbix and PRTG, alerts sorted by severity", "Supervision SNMPv3 avec Zabbix et PRTG, alertes classées par niveau de gravité"),
                t("GLPI tickets opened and closed automatically", "Ouverture et clôture automatiques des tickets GLPI")]),
            (t("Migration to Microsoft Azure – SGHP", "Migration vers Microsoft Azure – SGHP"), [
                t("Inventory, firewall and access rules, testing after migration", "Inventaire de l’existant, règles de pare-feu et d’accès, tests après migration")]),
            (t("Hybrid cloud – personal lab", "Cloud hybride – laboratoire personnel"), [
                t("On-site FortiGate connected to Azure and AWS over IPsec and BGP, with route filtering", "FortiGate sur site relié à Azure et AWS en IPsec et BGP, avec filtrage des routes")]),
        ],
        education=[
            ("2024 - 2026", t("MBA, Management & Project Management", "MBA Management & Gestion de projet")),
            ("2021 - 2023", t("Master’s in Networks & Telecommunications (comparable to level 7, ENIC-NARIC France)", "Master Réseaux & Télécommunications (comparable au niveau 7, ENIC-NARIC France)")),
            ("Certifications", t("Aviatrix Multicloud Network Associate; Huawei HCIA Routing & Switching; Huawei HCIA Cloud Computing", "Aviatrix Multicloud Network Associate ; Huawei HCIA Routing & Switching ; Huawei HCIA Cloud Computing")),
            (t("Cisco Networking Academy courses", "Formations Cisco Networking Academy"), "CCNP Core Networking, CCNA SRWE, Network Security, Network Defense"),
            (t("Languages", "Langues"), t("French (fluent), English (fluent)", "français (courant), anglais (courant)")),
        ],
        heads=(t("PROFILE", "PROFIL"), t("PROFESSIONAL EXPERIENCE", "EXPÉRIENCE PROFESSIONNELLE"), t("TECHNICAL SKILLS", "COMPÉTENCES TECHNIQUES"), t("TECHNICAL PROJECTS", "PROJETS TECHNIQUES"), t("EDUCATION AND CERTIFICATIONS", "FORMATION ET CERTIFICATIONS")),
    )


EN = dict(lang="en", file="CV_Tarek_MEDJOUB_EN.pdf", title="Tarek Medjoub - Resume", colon=":", **cv(lambda en, fr: en))
FR = dict(lang="fr", file="CV_Tarek_MEDJOUB.pdf", title="Tarek Medjoub - CV", colon=" :", **cv(lambda en, fr: fr))

CSS = """
@page{size:A4;margin:15mm 20mm 14mm}
*{box-sizing:border-box;margin:0;padding:0}
body{font:10.5pt/1.32 Calibri,Carlito,Arial,sans-serif;color:#111}
header{text-align:center}
h1{font-size:16pt;line-height:1.2}
.role{font-size:13pt;color:#2f5496}
h2{font-size:13.5pt;line-height:1.2;font-weight:400;color:#2f5496;text-align:center;border:2.2pt solid #2f5496;padding:3.5pt;margin:10pt 0 6pt;break-after:avoid}
h2.np{break-before:page;margin-top:0}
h3{font-size:10.5pt;font-weight:400;margin-top:6pt;break-after:avoid}
h3.pr{font-weight:700}
h4{font-size:10.5pt;font-weight:700;font-style:italic;margin:2pt 0 0 13pt;break-after:avoid}
ul{padding-left:38px;margin-top:1pt}
li{break-inside:avoid;padding-left:3px}
.ed p{margin-bottom:2pt}
"""


def page(c):
    e, k = (lambda s: html.escape(s, quote=False)), c["colon"]
    ul = lambda items: "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
    h = [f"<h2>{e(x)}</h2>" for x in c["heads"]]
    jobs = "".join(f"<h3><strong>{e(d)} –</strong> {e(t)} – {e(o)}, <strong>{e(p)}</strong>{k}</h3>"
                   + "".join((f"<h4>{e(r)}</h4>" if r else "") + ul(map(e, b)) for r, b in parts) for d, t, o, p, parts in c["jobs"])
    projects = "".join(f'<h3 class="pr">{e(t)}</h3>{ul(map(e, b))}' for t, b in c["projects"])
    skills = ul(f"<strong>{e(a)}{k}</strong> {e(b)}" for a, b in c["skills"])
    edu = "".join(f"<p><strong>{e(a)}{k}</strong> {e(b)}</p>" for a, b in c["education"])
    return (f'<!DOCTYPE html><html lang="{c["lang"]}"><head><meta charset="utf-8"><title>{e(c["title"])}</title><style>{CSS}</style></head><body>'
            f'<header><h1>Tarek MEDJOUB</h1><p class="role">{e(c["role"])}</p>{"".join(f"<p>{e(x)}</p>" for x in c["contact"])}</header>'
            f'{h[0]}<p>{e(c["profile"])}</p>{h[1]}{jobs}{h[2].replace("<h2>", chr(60) + "h2 class=np>")}{skills}{h[3]}{projects}{h[4]}<div class="ed">{edu}</div></body></html>')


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

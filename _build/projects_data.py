"""Case-study content. Each page builder receives an L() language context."""
from common import code, table, bullets, steps, dcards, note, topo_svg

PROJECTS = [
    dict(id="sdwan", tagline="Fortinet · SD-WAN · BGP", kind=("production + lab", "production + lab"),
         title=("SD-WAN Enterprise Migration", "Migration SD-WAN d’entreprise"),
         card=("Moved a four-site enterprise from MPLS and static routes to a hub-and-spoke Fortinet SD-WAN: two ISPs per site, IPsec IKEv2 / AES-256 and BGP/OSPF. Validated in EVE-NG before cutover.",
               "Passage d’une entreprise de quatre sites du MPLS et des routes statiques à un SD-WAN Fortinet en étoile : deux FAI par site, IPsec IKEv2 / AES-256 et BGP/OSPF. Validé sous EVE-NG avant la bascule."),
         facts=[("4", ("sites", "sites")), ("2×", ("ISP / site", "FAI / site")), ("≈1.5s", ("lab failover", "bascule en lab"))],
         chips=["FortiGate", "IPsec", "BGP", "OSPF"]),
    dict(id="hybrid-cloud", tagline="FortiGate · Azure · AWS", kind=("lab", "lab"),
         title=("Hybrid Cloud Architecture", "Architecture cloud hybride"),
         card=("An on-premises FortiGate connected to Azure VPN Gateway and AWS Transit Gateway with route-based IPsec, BGP route exchange, strict prefix filtering and centralised PRTG monitoring.",
               "Un FortiGate local relié à Azure VPN Gateway et AWS Transit Gateway en IPsec route-based, avec échange BGP, filtrage strict des préfixes et supervision PRTG centralisée."),
         facts=[("2", ("clouds", "clouds")), ("3", ("BGP peers", "pairs BGP")), ("0", ("static routes to cloud", "route statique vers le cloud"))],
         chips=["Azure", "AWS", "IPsec", "BGP", "PRTG"]),
    dict(id="mpls-l3vpn", tagline="MPLS · L3VPN · MP-BGP", kind=("lab + design", "lab + conception"),
         title=("MPLS L3VPN Multi-site Design", "Conception MPLS L3VPN multisite"),
         card=("A provider-style MPLS core (OSPF + LDP) carrying two customers in separate VRFs, MP-BGP VPNv4 through a route reflector, and a shared-services VRF reachable by both through route-target import/export.",
               "Un cœur MPLS de type opérateur (OSPF + LDP) transportant deux clients dans des VRF séparées, MP-BGP VPNv4 via un route reflector, et une VRF de services partagés accessible aux deux grâce aux route-targets."),
         facts=[("2", ("customer VRFs", "VRF clients")), ("1", ("route reflector", "route reflector")), ("0", ("customer routes on P", "route client sur les P"))],
         chips=["MPLS", "LDP", "VRF", "MP-BGP", "OSPF"]),
    dict(id="lan-optimization", tagline="VLAN · OSPF · HSRP · ACL", kind=("design + lab", "conception + lab"),
         title=("LAN Architecture Optimisation", "Optimisation de l’architecture LAN"),
         card=("Replaced a flat /16 network (800+ hosts in one broadcast domain) with a 3-tier core/distribution/access design: VLAN segmentation, OSPF, HSRP gateways, ACLs and SNMPv3.",
               "Remplacement d’un réseau à plat en /16 (plus de 800 hôtes dans un seul domaine de diffusion) par une architecture 3 couches : VLAN, OSPF, passerelles HSRP, ACL et SNMPv3."),
         facts=[("3", ("tiers", "couches")), ("/16 → /24", ("broadcast domains", "domaines de diffusion")), ("HSRP", ("gateway HA", "passerelle HA"))],
         chips=["VLAN", "OSPF", "HSRP", "ACL", "SNMPv3"]),
    dict(id="monitoring-stack", tagline="Zabbix · PRTG · GLPI", kind=("operations", "exploitation"),
         title=("Monitoring & Alerting Stack", "Supervision & alerting"),
         card=("Zabbix SNMPv3 polling, severity-based triggers and automatic GLPI tickets, with NOC dashboards. Every alert becomes a tracked incident instead of an email nobody reads.",
               "Collecte SNMPv3 Zabbix, déclencheurs par niveau de sévérité et tickets GLPI automatiques, avec tableaux de bord NOC. Chaque alerte devient un incident suivi, pas un e-mail ignoré."),
         facts=[],
         chips=["Zabbix", "PRTG", "SNMPv3", "GLPI"]),
]


# ═════════════════════════ SD-WAN ═════════════════════════
def sdwan(x):
    t = x.t
    topo = topo_svg(
        [("A", "FG-SITE-A", "FG-100F · AS65002", 110, 50, "fw"),
         ("B", "FG-SITE-B", "FG-100F · AS65003", 110, 150, "fw"),
         ("C", "FG-SITE-C", "FG-60F · AS65004", 110, 250, "fw"),
         ("I1", "ISP-1", t("primary", "principal"), 300, 90, "cl"),
         ("I2", "ISP-2", t("backup", "secours"), 300, 210, "cl"),
         ("HQ", "FG-HQ (hub)", "FG-200E · AS65001", 490, 150, "rt"),
         ("FM", "FortiManager", t("mgmt VLAN", "VLAN mgmt"), 600, 60, "sv"),
         ("FA", "FortiAnalyzer", t("90-day logs", "logs 90 j"), 600, 240, "sv")],
        [("A", "I1", "", "h"), ("B", "I1", "", "h"), ("C", "I1", "", "h"),
         ("A", "I2", "", ""), ("B", "I2", "", ""), ("C", "I2", "", ""),
         ("I1", "HQ", "100M", "h"), ("I2", "HQ", "50M", ""), ("HQ", "FM", "", "t"), ("HQ", "FA", "", "t")],
        w=680, h=300,
        caption=t("Hub-and-spoke overlay: two IPsec tunnels per spoke (one per ISP), BGP over each tunnel, OSPF towards the LANs.",
                  "Overlay en étoile : deux tunnels IPsec par agence (un par FAI), BGP sur chaque tunnel, OSPF vers les LAN."))
    ftl = f"""<div class="ftl">
  <div class="mono" style="font-size:12px;color:var(--muted)">{t('Failover timeline: ISP-1 failure at Site A (EVE-NG lab)', 'Chronologie de bascule : panne ISP-1 sur le site A (lab EVE-NG)')}</div>
  <div class="ftl-track"><div class="ftl-line"></div>
    <div class="ftl-pt" style="left:0%;--c:var(--red)"><i></i><b>t = 0 s</b></div>
    <div class="ftl-pt" style="left:33.3%;--c:var(--red)"><i></i><b>{t('0.5 s', '0,5 s')}</b></div>
    <div class="ftl-pt" style="left:66.6%;--c:var(--amber)"><i></i><b>{t('1.0 s', '1,0 s')}</b></div>
    <div class="ftl-pt" style="left:100%;--c:var(--green)"><i></i><b>{t('1.5 s', '1,5 s')}</b></div>
  </div>
  <div class="ftl-legend">
    <div style="--c:var(--red)"><b>0 s</b>{t('ISP-1 link fails', 'Le lien ISP-1 tombe')}</div>
    <div style="--c:var(--red)"><b>{t('0.5 s', '0,5 s')}</b>{t('First probe lost', 'Première sonde perdue')}</div>
    <div style="--c:var(--amber)"><b>{t('1.0 s', '1,0 s')}</b>{t('Packet loss over the SLA threshold', 'Perte au-dessus du seuil SLA')}</div>
    <div style="--c:var(--green)"><b>{t('1.5 s', '1,5 s')}</b>{t('3rd failed probe: member marked dead, traffic on ISP-2', '3ᵉ sonde perdue : membre déclaré mort, trafic sur ISP-2')}</div>
  </div>
  <div class="ftl-cmp">
    <div style="--c:var(--red)"><span>{t('Before: static routes', 'Avant : routes statiques')}</span><b>3–5 min</b><div class="ftl-bar"><i style="width:100%"></i></div></div>
    <div style="--c:var(--green)"><span>{t('After: SD-WAN SLA steering (lab)', 'Après : orientation SLA SD-WAN (lab)')}</span><b>{t('≈1.5 s', '≈1,5 s')}</b><div class="ftl-bar"><i style="width:1.5%"></i></div></div>
  </div>
</div>"""

    # ───────────── extra engineering detail ─────────────
    X = {}
    X["scope"] = (t("Scope", "Périmètre"), f"""
<h2>{t('Scope, stakeholders &amp; constraints', 'Périmètre, parties prenantes &amp; contraintes')}</h2>
{table([t('Item', 'Élément'), t('Detail', 'Détail')],
       [[t('Sites', 'Sites'), t('HQ (hub) + 3 branches (spokes) on a multisite industrial network', 'Siège (hub) + 3 agences (spokes) sur un réseau industriel multisite')],
        [t('Devices', 'Équipements'), 'FG-200E (HQ) · 2 × FG-100F · 1 × FG-60F · FortiManager · FortiAnalyzer'],
        [t('Underlay', 'Underlay'), t('Two internet links per site (ISP-1 primary, ISP-2 backup) replacing MPLS + static routes', 'Deux liens internet par site (ISP-1 principal, ISP-2 secours) en remplacement du MPLS + routes statiques')],
        [t('Team', 'Équipe'), t('4 technicians + 2 engineers, led by me as network security project lead', '4 techniciens + 2 ingénieurs, encadrés par moi en tant que chef de projet sécurité réseau')],
        [t('Out of scope', 'Hors périmètre'), t('LAN redesign, Wi-Fi, server migration, telephony platform changes', 'Refonte LAN, Wi-Fi, migration serveurs, changement de plateforme téléphonique')]])}
<h3>{t('Constraints', 'Contraintes')}</h3>
{bullets([t('<strong>Production lines must not stop:</strong> every change in night or weekend windows, with a tested rollback.', '<strong>Les lignes de production ne doivent pas s’arrêter :</strong> chaque changement en fenêtre de nuit ou de week-end, avec retour arrière testé.'),
          t('<strong>Mixed link quality:</strong> ISP-2 at the smallest site is only 20 Mb/s, so probes and BGP timers had to be gentle.', '<strong>Qualité de liens hétérogène :</strong> ISP-2 sur le plus petit site ne fait que 20 Mb/s, il fallait donc des sondes et des timers BGP mesurés.'),
          t('<strong>Existing hardware:</strong> reuse the FortiGates already in place, no new appliance budget.', '<strong>Matériel existant :</strong> réutiliser les FortiGate déjà en place, sans budget pour de nouveaux boîtiers.'),
          t('<strong>Operations handover:</strong> the NOC team had to run it without me afterwards, so documentation was part of the deliverable.', '<strong>Passation à l’exploitation :</strong> l’équipe NOC devait l’exploiter sans moi ensuite, la documentation faisait donc partie du livrable.')])}
<h3>{t('Who was involved (RACI)', 'Qui était impliqué (RACI)')}</h3>
{table([t('Activity', 'Activité'), t('Project lead (me)', 'Chef de projet (moi)'), t('Network engineers', 'Ingénieurs réseau'), t('Technicians', 'Techniciens'), t('IT manager', 'Responsable IT'), t('ISPs', 'Opérateurs')],
       [[t('Design (HLD / LLD)', 'Conception (HLD / LLD)'), 'A / R', 'C', 'I', 'C', '—'],
        [t('Lab build &amp; tests', 'Maquette &amp; tests'), 'A', 'R', 'C', 'I', '—'],
        [t('Change approval', 'Validation du changement'), 'R', 'I', 'I', 'A', 'I'],
        [t('Cutover execution', 'Exécution de la bascule'), 'A', 'R', 'R', 'I', 'C'],
        [t('Link delivery &amp; tests', 'Livraison &amp; tests des liens'), 'A', 'C', 'R', 'I', 'R'],
        [t('Runbooks &amp; handover', 'Procédures &amp; passation'), 'A / R', 'C', 'C', 'I', '—']])}
<p class="mono" style="font-size:12.5px;color:var(--muted)">R = {t('responsible', 'réalise')} · A = {t('accountable', 'approuve / responsable final')} · C = {t('consulted', 'consulté')} · I = {t('informed', 'informé')}</p>""")

    X["asis"] = (t("As-is audit", "Audit de l’existant"), f"""
<h2>{t('As-is audit: what was wrong', 'Audit de l’existant : ce qui n’allait pas')}</h2>
<p>{t('Before designing anything, I audited the existing WAN: routing tables, firewall policies, link usage and incident history. Each finding was ranked by business impact.', 'Avant toute conception, j’ai audité le WAN existant : tables de routage, politiques de pare-feu, usage des liens et historique des incidents. Chaque constat a été classé par impact métier.')}</p>
{table(['#', t('Finding', 'Constat'), t('Impact', 'Impact'), t('Severity', 'Sévérité')],
       [['F-01', t('Failover relied on static routes changed by hand or by slow tracking', 'La bascule reposait sur des routes statiques modifiées à la main ou par un tracking lent'), t('3–5 min outage per link failure', '3 à 5 min de coupure par panne de lien'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-02', t('One active path per site; the second link was idle', 'Un seul chemin actif par site ; le second lien restait inutilisé'), t('Paid bandwidth wasted, no load sharing', 'Bande passante payée et inutilisée, aucun partage de charge'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-03', t('Part of the intersite traffic crossed MPLS unencrypted', 'Une partie du trafic inter-sites traversait le MPLS en clair'), t('Confidentiality risk', 'Risque de confidentialité'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-04', t('No application visibility on the WAN', 'Aucune visibilité applicative sur le WAN'), t('VoIP issues impossible to explain', 'Problèmes VoIP impossibles à expliquer'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-05', t('Broad intersite rules (any service between sites)', 'Règles inter-sites trop larges (tout service entre sites)'), t('Lateral movement possible', 'Mouvement latéral possible'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-06', t('Configs edited device by device, no central template', 'Configs modifiées équipement par équipement, sans modèle central'), t('Drift and inconsistent sites', 'Dérive et sites incohérents'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-07', t('Monitoring only checked up/down', 'La supervision ne vérifiait que up/down'), t('Degraded links went unnoticed', 'Les liens dégradés passaient inaperçus'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>']])}""")

    X["requirements"] = (t("Requirements", "Exigences"), f"""
<h2>{t('Requirements &amp; acceptance criteria', 'Exigences &amp; critères d’acceptation')}</h2>
<p>{t('Each requirement maps to at least one test in the validation plan, so "done" was measurable, not a feeling.', 'Chaque exigence est reliée à au moins un test du plan de validation : « terminé » était mesurable, pas une impression.')}</p>
{table(['ID', t('Requirement', 'Exigence'), t('Acceptance criterion', 'Critère d’acceptation'), t('Test', 'Test')],
       [['REQ-01', t('Automatic failover on link loss', 'Bascule automatique en cas de perte de lien'), t('Traffic on the backup path in under 3 s', 'Trafic sur le chemin de secours en moins de 3 s'), 'TC-01, TC-02'],
        ['REQ-02', t('Failover on link degradation, not only loss', 'Bascule sur dégradation, pas seulement sur perte'), t('Steering when latency &gt; 100 ms or loss &gt; 2 %', 'Bascule si latence &gt; 100 ms ou pertes &gt; 2 %'), 'TC-03'],
        ['REQ-03', t('VoIP keeps working during failover', 'La VoIP fonctionne pendant la bascule'), t('Active call survives with a short glitch only', 'Un appel en cours survit avec seulement une micro-coupure'), 'TC-04'],
        ['REQ-04', t('All intersite traffic encrypted', 'Tout le trafic inter-sites chiffré'), t('No clear-text flow between sites (packet capture)', 'Aucun flux en clair entre sites (capture de paquets)'), 'TC-07'],
        ['REQ-05', t('Bulk traffic off the primary link', 'Gros volumes hors du lien principal'), t('Backups and updates use ISP-2 when it is healthy', 'Sauvegardes et mises à jour sur ISP-2 quand il est sain'), 'TC-05'],
        ['REQ-06', t('Automatic, stable fail-back', 'Retour automatique et stable'), t('Back to ISP-1 after 5 good probes, no flapping', 'Retour sur ISP-1 après 5 sondes OK, sans oscillation'), 'TC-06'],
        ['REQ-07', t('Least-privilege intersite policy', 'Politique inter-sites au moindre privilège'), t('Only listed services allowed; others logged and denied', 'Seuls les services listés passent ; le reste est journalisé et refusé'), 'TC-08'],
        ['REQ-08', t('Central management and 90-day logs', 'Gestion centralisée et logs sur 90 jours'), t('All sites from FortiManager; logs in FortiAnalyzer', 'Tous les sites via FortiManager ; logs dans FortiAnalyzer'), 'TC-09'],
        ['REQ-09', t('A new branch can be added quickly', 'Ajout rapide d’une nouvelle agence'), t('One template + one BGP neighbor on the hub', 'Un modèle + un voisin BGP sur le hub'), 'TC-10']])}""")

    tun = []
    for n, (site, sh) in enumerate([("Site A", "SITEA"), ("Site B", "SITEB"), ("Site C", "SITEC")]):
        for k, isp in enumerate(["ISP1", "ISP2"]):
            net = 2 * n + k + 1
            tun.append([f'{sh}-{isp}', f'HQ-{isp}', f'10.255.{net}.0/30', f'10.255.{net}.1', f'10.255.{net}.2', '200' if k == 0 else '100'])
    X["lld"] = (t("Low-level design", "Conception détaillée"), f"""
<h2>{t('Low-level design', 'Conception détaillée (LLD)')}</h2>
<h3>{t('Interface plan (every FortiGate)', 'Plan d’interfaces (chaque FortiGate)')}</h3>
{table([t('Interface', 'Interface'), t('Role', 'Rôle'), t('Addressing', 'Adressage'), t('Notes', 'Remarques')],
       [['wan1', 'ISP-1 ' + t('(primary)', '(principal)'), t('Public IP from ISP-1', 'IP publique ISP-1'), t('PPPoE on two sites in production', 'PPPoE sur deux sites en production')],
        ['wan2', 'ISP-2 ' + t('(backup)', '(secours)'), t('Public IP from ISP-2', 'IP publique ISP-2'), t('Ubiquiti radio / xDSL depending on site', 'Radio Ubiquiti / xDSL selon le site')],
        ['internal', 'LAN', '10.&lt;site&gt;.0.0/16', t('OSPF area 0 towards the core switch', 'OSPF area 0 vers le cœur de réseau')],
        ['mgmt', t('Management', 'Administration'), '10.&lt;site&gt;.254.0/24', t('FortiManager / FortiAnalyzer reachability', 'Joignabilité FortiManager / FortiAnalyzer')],
        ['loopback0', t('Router ID / probes source', 'Router ID / source des sondes'), '10.&lt;site&gt;.255.1/32', t('Stable ID, independent of links', 'Identifiant stable, indépendant des liens')]])}
<h3>{t('Overlay tunnels (all sites)', 'Tunnels overlay (tous les sites)')}</h3>
{table([t('Hub tunnel', 'Tunnel hub'), t('Spoke tunnel', 'Tunnel agence'), t('Subnet', 'Sous-réseau'), 'HQ', 'Spoke', 'local-pref'], tun)}
<h3>{t('Naming conventions', 'Conventions de nommage')}</h3>
{table([t('Object', 'Objet'), t('Pattern', 'Format'), t('Example', 'Exemple')],
       [[t('Tunnel (spoke side)', 'Tunnel (côté agence)'), 'HQ-&lt;ISP&gt;', 'HQ-ISP1'], [t('Tunnel (hub side)', 'Tunnel (côté hub)'), '&lt;SITE&gt;-&lt;ISP&gt;', 'SITEB-ISP2'],
        [t('Health check', 'Sonde SLA'), 'SLA-&lt;CLASS&gt;', 'SLA-VOIP'], [t('SD-WAN rule', 'Règle SD-WAN'), '&lt;APP&gt;-&lt;BEHAVIOUR&gt;', 'VoIP-Preferred-ISP1'],
        [t('Address group', 'Groupe d’adresses'), 'GRP-&lt;ROLE&gt;', 'GRP-VOIP-SERVERS'], [t('Route map', 'Route-map'), 'RM-&lt;PEER&gt;-&lt;DIR&gt;', 'RM-ISP1-IN']])}""")

    X["ipsec"] = (t("IPsec parameters", "Paramètres IPsec"), f"""
<h2>{t('IPsec parameters and why', 'Paramètres IPsec et justification')}</h2>
{table([t('Parameter', 'Paramètre'), t('Value', 'Valeur'), t('Why', 'Pourquoi')],
       [['IKE', 'v2', t('Fewer messages, built-in DPD and NAT-T, better rekey behaviour', 'Moins d’échanges, DPD et NAT-T intégrés, meilleur renouvellement des clés')],
        [t('Phase 1 proposal', 'Proposition phase 1'), 'AES-256 / SHA-256', t('Strong and hardware-accelerated on FortiGate', 'Robuste et accéléré matériellement sur FortiGate')],
        [t('DH group', 'Groupe DH'), '14 (2048-bit)', t('Minimum acceptable today; supported by every model in the estate', 'Minimum acceptable aujourd’hui ; supporté par tous les modèles du parc')],
        [t('Phase 2', 'Phase 2'), t('AES-256 / SHA-256, PFS group 14', 'AES-256 / SHA-256, PFS groupe 14'), t('A compromised key does not expose earlier sessions', 'Une clé compromise n’expose pas les sessions passées')],
        [t('Lifetimes', 'Durées de vie'), 'P1 86 400 s · P2 3 600 s', t('Frequent data-key rotation without constant renegotiation', 'Rotation fréquente des clés sans renégociation permanente')],
        ['DPD', t('on-idle, 3 × 5 s', 'on-idle, 3 × 5 s'), t('Backup detection if probes and BFD both miss a failure', 'Détection de secours si sondes et BFD ratent une panne')],
        [t('Mode', 'Mode'), 'route-based', t('BGP, SD-WAN and policies sit on top of the tunnel interfaces', 'BGP, SD-WAN et politiques s’appuient sur les interfaces tunnel')],
        [t('Authentication', 'Authentification'), t('PSK per tunnel (32+ chars)', 'PSK par tunnel (32+ caractères)'), t('Simple to run; certificates planned as a next step', 'Simple à exploiter ; certificats prévus en étape suivante')]])}""")

    X["rules"] = (t("SD-WAN rules", "Règles SD-WAN"), f"""
<h2>{t('SD-WAN health checks and rules', 'Sondes SLA et règles SD-WAN')}</h2>
<h3>{t('Health checks', 'Sondes SLA')}</h3>
{table([t('Name', 'Nom'), t('Target', 'Cible'), t('Protocol', 'Protocole'), t('Interval × fail / recover', 'Intervalle × échec / retour'), t('SLA thresholds', 'Seuils SLA')],
       [['SLA-VOIP', t('HQ voice gateway', 'Passerelle voix du siège'), 'ping', '500 ms × 3 / 5', t('latency 100 ms · jitter 20 ms · loss 2 %', 'latence 100 ms · gigue 20 ms · pertes 2 %')],
        ['SLA-APPS', t('HQ application server', 'Serveur applicatif du siège'), 'http', '1 s × 3 / 5', t('latency 150 ms · loss 3 %', 'latence 150 ms · pertes 3 %')],
        ['SLA-INET', t('Two public resolvers', 'Deux résolveurs publics'), 'dns', '1 s × 5 / 5', t('loss 5 %', 'pertes 5 %')]])}
<h3>{t('Rules (evaluated top to bottom)', 'Règles (évaluées de haut en bas)')}</h3>
{table(['#', t('Traffic', 'Trafic'), t('Strategy', 'Stratégie'), t('Preferred → fallback', 'Préféré → secours'), t('Health check', 'Sonde')],
       [['1', 'VoIP (SIP/RTP)', t('SLA (manual priority)', 'SLA (priorité manuelle)'), 'ISP-1 → ISP-2', 'SLA-VOIP'],
        ['2', t('Business apps (ERP, RDP, file shares)', 'Applications métier (ERP, RDP, partages)'), t('Best quality: latency', 'Meilleure qualité : latence'), t('lowest latency member', 'membre à plus faible latence'), 'SLA-APPS'],
        ['3', t('Backups, updates, bulk transfers', 'Sauvegardes, mises à jour, transferts'), t('SLA (manual priority)', 'SLA (priorité manuelle)'), 'ISP-2 → ISP-1', 'SLA-INET'],
        ['4', t('Internet (backhauled to HQ)', 'Internet (via le siège)'), t('Lowest cost (SLA)', 'Coût le plus bas (SLA)'), 'ISP-1 → ISP-2', 'SLA-INET'],
        ['—', t('Anything else', 'Tout le reste'), t('Implicit rule: ECMP by source IP', 'Règle implicite : ECMP par IP source'), t('both members', 'les deux membres'), '—']])}
{note(t('Why VoIP uses a manual priority instead of "best quality": best-quality mode can move a call between links when latency changes by a few milliseconds. Pinning VoIP to ISP-1 while it meets the SLA keeps calls stable.', 'Pourquoi la VoIP utilise une priorité manuelle plutôt que « meilleure qualité » : ce mode peut déplacer un appel d’un lien à l’autre pour quelques millisecondes d’écart. Garder la VoIP sur ISP-1 tant qu’il respecte la SLA stabilise les appels.'))}""")

    X["routing"] = (t("Routing design", "Conception du routage"), f"""
<h2>{t('Routing design', 'Conception du routage')}</h2>
{table([t('Element', 'Élément'), t('Design', 'Conception')],
       [['BGP', t('eBGP over each tunnel: hub AS65001, one private AS per site (65002–65004)', 'eBGP dans chaque tunnel : hub AS65001, un AS privé par site (65002–65004)')],
        [t('Timers', 'Timers'), t('keepalive 10 s / hold 30 s, BFD 300 ms × 3', 'keepalive 10 s / hold 30 s, BFD 300 ms × 3')],
        [t('Spoke advertises', 'L’agence annonce'), t('Its own /16 only (prefix list out)', 'Uniquement son /16 (prefix-list en sortie)')],
        [t('Hub advertises', 'Le hub annonce'), t('Default route (internet backhaul) + 10.0.0.0/8 summary', 'Route par défaut (internet via siège) + agrégat 10.0.0.0/8')],
        [t('Path preference', 'Préférence de chemin'), t('local-pref 200 on ISP-1 tunnels, 100 on ISP-2 (inbound, spoke side)', 'local-pref 200 sur les tunnels ISP-1, 100 sur ISP-2 (en entrée, côté agence)')],
        [t('Return path', 'Chemin retour'), t('Hub prepends its AS once on ISP-2 sessions so returns also prefer ISP-1', 'Le hub ajoute son AS une fois sur les sessions ISP-2 pour que le retour préfère aussi ISP-1')],
        [t('Into the LAN', 'Vers le LAN'), t('BGP redistributed into OSPF as E2, metric 20, tag 65000', 'BGP redistribué dans OSPF en E2, métrique 20, tag 65000')],
        [t('Loop prevention', 'Prévention des boucles'), t('Routes tagged 65000 are denied when redistributing OSPF back into BGP', 'Les routes taguées 65000 sont refusées lors de la redistribution d’OSPF vers BGP')]])}
<h3>{t('Hub: neighbors and outbound filtering', 'Hub : voisins et filtrage en sortie')}</h3>
{code('FortiOS 7.4 · FG-HQ', '''
config router prefix-list
    edit "PL-TO-SPOKES"
        config rule
            edit 1
                set prefix 0.0.0.0 0.0.0.0
            next
            edit 2
                set prefix 10.0.0.0 255.0.0.0
            next
        end
    next
end
config router route-map
    edit "RM-ISP2-OUT"
        config rule
            edit 1
                set set-aspath "65001"
            next
        end
    next
end
config router bgp
    set as 65001
    set router-id 10.1.255.1
    set keepalive-timer 10
    set holdtime-timer 30
    config neighbor
        edit "10.255.1.2"
            set remote-as 65002
            set prefix-list-out "PL-TO-SPOKES"
            set bfd enable
        next
        edit "10.255.2.2"
            set remote-as 65002
            set prefix-list-out "PL-TO-SPOKES"
            set route-map-out "RM-ISP2-OUT"
            set bfd enable
        next
    end
end''')}""")

    X["qos"] = (t("QoS", "QoS"), f"""
<h2>{t('Traffic shaping (QoS)', 'Mise en forme du trafic (QoS)')}</h2>
<p>{t('SD-WAN picks the path; shaping protects voice once traffic is on it, especially on the 20 Mb/s backup links.', 'Le SD-WAN choisit le chemin ; la mise en forme protège la voix une fois le trafic dessus, surtout sur les liens de secours à 20 Mb/s.')}</p>
{table([t('Class', 'Classe'), t('Traffic', 'Trafic'), t('Priority', 'Priorité'), t('Guaranteed', 'Garanti'), t('Maximum', 'Maximum'), 'DSCP'],
       [['Voice', 'SIP / RTP', t('High', 'Haute'), '2 Mb/s', '—', 'EF (46)'],
        ['Business', 'ERP, RDP, SMB', t('Medium', 'Moyenne'), '30 %', '—', 'AF31 (26)'],
        ['Default', t('Web, other', 'Web, autres'), t('Medium', 'Moyenne'), '—', '—', '0'],
        ['Bulk', t('Backups, updates', 'Sauvegardes, mises à jour'), t('Low', 'Basse'), '—', t('60 % of the link', '60 % du lien'), 'CS1 (8)']])}""")

    X["migration"] = (t("Migration plan", "Plan de migration"), f"""
<h2>{t('Migration plan &amp; cutover runbook', 'Plan de migration &amp; procédure de bascule')}</h2>
<h3>{t('Phases', 'Phases')}</h3>
{table([t('Phase', 'Phase'), t('Content', 'Contenu'), t('Exit criterion', 'Critère de sortie')],
       [['0', t('Lab: full replica in EVE-NG, all tests run', 'Lab : maquette complète sous EVE-NG, tous les tests passés'), t('Test plan 100 % green', 'Plan de tests 100 % vert')],
        ['1', t('Second ISP links delivered and tested at every site', 'Seconds liens FAI livrés et testés sur chaque site'), t('Throughput and latency baseline recorded', 'Débit et latence de référence relevés')],
        ['2', t('HQ hub: tunnels, BGP, policies (MPLS still in place)', 'Hub du siège : tunnels, BGP, politiques (MPLS toujours en place)'), t('Hub stable 48 h', 'Hub stable 48 h')],
        ['3', t('Pilot: smallest branch (Site C) moved to SD-WAN', 'Pilote : la plus petite agence (site C) passée en SD-WAN'), t('One week without incident', 'Une semaine sans incident')],
        ['4', t('Sites A and B, one per night', 'Sites A et B, un par nuit'), t('Same post-checks as the pilot', 'Mêmes vérifications que le pilote')],
        ['5', t('Remove old static routes and MPLS policies', 'Suppression des anciennes routes statiques et politiques MPLS'), t('As-built documentation signed off', 'Documentation finale validée')]])}
<h3>{t('Cutover runbook (one branch)', 'Procédure de bascule (une agence)')}</h3>
{table(['T', t('Step', 'Étape'), t('Check', 'Vérification')],
       [[t('D-7', 'J-7'), t('Change request approved, users informed', 'Demande de changement approuvée, utilisateurs informés'), t('Approval reference', 'Référence d’approbation')],
        [t('D-1', 'J-1'), t('Config backup + FortiManager revision; policy package installed in preview', 'Sauvegarde config + révision FortiManager ; package de politiques en prévisualisation'), t('Preview shows only expected changes', 'La prévisualisation ne montre que les changements attendus')],
        ['T+0', t('Push the template from FortiManager', 'Déploiement du modèle depuis FortiManager'), t('Install log without errors', 'Journal d’installation sans erreur')],
        ['T+5', t('Tunnels and BGP', 'Tunnels et BGP'), '<code>diagnose vpn tunnel list</code> · <code>get router info bgp summary</code>'],
        ['T+10', t('SD-WAN members and SLA', 'Membres SD-WAN et SLA'), '<code>diagnose sys sdwan health-check</code>'],
        ['T+15', t('Move the default route from static to SD-WAN', 'Passage de la route par défaut du statique au SD-WAN'), t('Traceroute to HQ goes through the tunnel', 'Le traceroute vers le siège passe par le tunnel')],
        ['T+20', t('User tests: call HQ, open ERP, copy a file', 'Tests utilisateurs : appel vers le siège, ouverture ERP, copie de fichier'), t('All pass', 'Tous réussis')],
        ['T+30', t('Failover test: unplug wan1, then plug it back', 'Test de bascule : débrancher wan1 puis le rebrancher'), t('Call stays up; fail-back after 5 probes', 'L’appel tient ; retour après 5 sondes')],
        ['T+45', t('Go / no-go and close the change', 'Go / no-go et clôture du changement'), t('Monitoring green in PRTG', 'Supervision verte dans PRTG')]])}
<h3>{t('Rollback (under 10 minutes)', 'Retour arrière (moins de 10 minutes)')}</h3>
{steps([(t('Trigger', 'Déclencheur'), t('Any post-check fails and cannot be fixed within 15 minutes.', 'Une vérification échoue et ne peut pas être corrigée en 15 minutes.')),
        (t('Restore', 'Restauration'), t('Re-install the previous FortiManager revision; the static default route returns with it.', 'Réinstallation de la révision FortiManager précédente ; la route statique par défaut revient avec elle.')),
        (t('Verify', 'Vérification'), t('Traffic back on the old path, users confirm, incident written up for the next attempt.', 'Trafic revenu sur l’ancien chemin, confirmation des utilisateurs, incident documenté pour la tentative suivante.'))])}""")

    X["risks"] = (t("Risk register", "Registre des risques"), f"""
<h2>{t('Risk register', 'Registre des risques')}</h2>
{table([t('Risk', 'Risque'), t('Likelihood', 'Probabilité'), t('Impact', 'Impact'), t('Mitigation', 'Mitigation')],
       [[t('Second ISP delivered late', 'Second FAI livré en retard'), t('Medium', 'Moyenne'), t('High', 'Haut'), t('Ordered first; pilot on the site whose link arrived first', 'Commandé en premier ; pilote sur le site dont le lien est arrivé d’abord')],
        [t('Lab differs from production (PPPoE, NAT)', 'Lab différent de la production (PPPoE, NAT)'), t('High', 'Haute'), t('Medium', 'Moyen'), t('Production-specific layer in FortiManager; pilot site first', 'Couche propre à la production dans FortiManager ; site pilote d’abord')],
        [t('BGP flapping on small links', 'Flaps BGP sur les petits liens'), t('Medium', 'Moyenne'), t('High', 'Haut'), t('Conservative timers + BFD; shaping keeps headroom for control traffic', 'Timers prudents + BFD ; la mise en forme réserve de la place au trafic de contrôle')],
        [t('Routing loop at redistribution', 'Boucle de routage à la redistribution'), t('Low', 'Faible'), t('High', 'Haut'), t('Route tagging, tested in the lab', 'Marquage des routes, testé en lab')],
        [t('Cutover overruns the window', 'La bascule dépasse la fenêtre'), t('Low', 'Faible'), t('High', 'Haut'), t('Timed runbook, go/no-go at T+45, 10-minute rollback', 'Procédure chronométrée, go/no-go à T+45, retour arrière en 10 minutes')],
        [t('Knowledge stays with one person', 'Le savoir reste chez une seule personne'), t('Medium', 'Moyenne'), t('Medium', 'Moyen'), t('Technicians ran the pilot steps; runbooks and training before handover', 'Les techniciens ont exécuté les étapes du pilote ; procédures et formation avant passation')]])}""")

    X["tests"] = (t("Test plan", "Plan de tests"), f"""
<h2>{t('Test plan (EVE-NG, then pilot site)', 'Plan de tests (EVE-NG, puis site pilote)')}</h2>
{table(['ID', t('Test', 'Test'), t('Method', 'Méthode'), t('Expected', 'Attendu'), t('Result', 'Résultat')],
       [['TC-01', t('ISP-1 hard failure', 'Panne franche ISP-1'), t('Shut wan1', 'Shutdown de wan1'), t('Traffic on ISP-2 &lt; 3 s', 'Trafic sur ISP-2 &lt; 3 s'), '<span style="color:var(--green)">' + t('≈1.5 s', '≈1,5 s') + '</span>'],
        ['TC-02', t('ISP-1 tunnel down only', 'Seul le tunnel ISP-1 tombe'), t('Block UDP 500/4500 upstream', 'Blocage UDP 500/4500 en amont'), t('BGP withdraw, BFD &lt; 1 s', 'Retrait BGP, BFD &lt; 1 s'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-03', t('ISP-1 degraded', 'ISP-1 dégradé'), t('Add 150 ms + 5 % loss (netem)', 'Ajout de 150 ms + 5 % de pertes (netem)'), t('VoIP moves to ISP-2', 'La VoIP passe sur ISP-2'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-04', t('Call during failover', 'Appel pendant la bascule'), t('SIP call, then TC-01', 'Appel SIP, puis TC-01'), t('Call stays up', 'L’appel tient'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-05', t('Bulk traffic placement', 'Placement des gros volumes'), t('Start a backup job', 'Lancement d’une sauvegarde'), t('Runs on ISP-2', 'Passe par ISP-2'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-06', t('Fail-back and flapping', 'Retour et oscillation'), t('Restore wan1, toggle it 3 times', 'Rétablir wan1, le basculer 3 fois'), t('Back after 5 probes, no flap', 'Retour après 5 sondes, sans oscillation'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-07', t('Encryption', 'Chiffrement'), t('Capture on wan1/wan2', 'Capture sur wan1/wan2'), t('Only ESP / IKE visible', 'Seuls ESP / IKE visibles'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-08', t('Policy enforcement', 'Application de la politique'), t('Try a non-listed port between sites', 'Essai d’un port non listé entre sites'), t('Denied and logged', 'Refusé et journalisé'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-09', t('Central logs', 'Logs centralisés'), t('Generate traffic, search FortiAnalyzer', 'Génération de trafic, recherche dans FortiAnalyzer'), t('Sessions visible from every site', 'Sessions visibles depuis chaque site'), '<span style="color:var(--green)">' + t('pass', 'OK') + '</span>'],
        ['TC-10', t('Add a branch', 'Ajout d’une agence'), t('Deploy a 4th spoke from the template', 'Déploiement d’une 4ᵉ agence depuis le modèle'), t('Up with one hub neighbor added', 'Opérationnelle avec un seul voisin ajouté au hub'), '<span style="color:var(--green)">' + t('pass (lab)', 'OK (lab)') + '</span>']])}""")

    X["monitoring"] = (t("Monitoring", "Supervision"), f"""
<h2>{t('Monitoring &amp; alerting', 'Supervision &amp; alertes')}</h2>
{table([t('What', 'Quoi'), t('Tool', 'Outil'), t('Alert when', 'Alerte si'), t('Severity', 'Sévérité')],
       [[t('SLA status per member', 'État SLA par membre'), 'FortiAnalyzer · SD-WAN events', t('member out of SLA &gt; 2 min', 'membre hors SLA &gt; 2 min'), t('Warning', 'Avertissement')],
        [t('Member dead', 'Membre mort'), t('SNMP trap + FortiAnalyzer', 'Trap SNMP + FortiAnalyzer'), t('immediately', 'immédiatement'), t('High', 'Haute')],
        [t('BGP neighbor down', 'Voisin BGP tombé'), t('PRTG SNMP sensor', 'Capteur SNMP PRTG'), t('&gt; 60 s', '&gt; 60 s'), t('High', 'Haute')],
        [t('Both members down (site isolated)', 'Les deux membres tombés (site isolé)'), 'PRTG + GLPI', t('immediately', 'immédiatement'), t('Disaster', 'Critique')],
        [t('Link usage', 'Utilisation des liens'), t('PRTG traffic sensors', 'Capteurs de trafic PRTG'), t('&gt; 85 % for 15 min', '&gt; 85 % pendant 15 min'), t('Warning', 'Avertissement')],
        [t('Latency / loss trend', 'Tendance latence / pertes'), t('FortiAnalyzer weekly report', 'Rapport hebdomadaire FortiAnalyzer'), t('reviewed every Monday', 'revu chaque lundi'), '—']])}""")

    X["troubleshooting"] = (t("Troubleshooting", "Dépannage"), f"""
<h2>{t('Troubleshooting guide for the NOC', 'Guide de dépannage pour le NOC')}</h2>
{table([t('Symptom', 'Symptôme'), t('First check', 'Première vérification'), t('Likely cause → fix', 'Cause probable → correction')],
       [[t('Site on ISP-2 although ISP-1 is up', 'Site sur ISP-2 alors qu’ISP-1 est actif'), '<code>diagnose sys sdwan health-check</code>', t('ISP-1 out of SLA (latency/loss) → open a ticket with ISP-1', 'ISP-1 hors SLA (latence/pertes) → ticket auprès d’ISP-1')],
        [t('Tunnel up, no traffic', 'Tunnel actif, pas de trafic'), '<code>get router info bgp summary</code>', t('BGP not established or no prefixes → check prefix lists and route maps', 'BGP non établi ou aucun préfixe → vérifier prefix-lists et route-maps')],
        [t('Tunnel does not come up', 'Le tunnel ne monte pas'), '<code>diagnose debug application ike -1</code>', t('Proposal or PSK mismatch, or UDP 500/4500 blocked → align phase 1, check the ISP', 'Proposition ou PSK différente, ou UDP 500/4500 bloqué → aligner la phase 1, vérifier le FAI')],
        [t('Calls choppy, links up', 'Appels hachés, liens actifs'), t('SLA jitter graph', 'Graphe de gigue SLA'), t('Jitter just below threshold → lower jitter threshold or check shaping', 'Gigue juste sous le seuil → baisser le seuil de gigue ou vérifier la mise en forme')],
        [t('Traffic flaps between links', 'Le trafic oscille entre les liens'), '<code>diagnose sys sdwan service</code>', t('Recovery too fast → raise recoverytime', 'Retour trop rapide → augmenter recoverytime')],
        [t('Large transfers fail, pings work', 'Gros transferts en échec, pings OK'), t('ping with DF bit and size 1400', 'ping avec DF et taille 1400'), t('MTU over IPsec → set tcp-mss on the tunnel', 'MTU sur IPsec → régler tcp-mss sur le tunnel')]])}""")

    X["deliverables"] = (t("Deliverables", "Livrables"), f"""
<h2>{t('Documentation delivered', 'Documentation livrée')}</h2>
{table([t('Document', 'Document'), t('Content', 'Contenu'), t('Audience', 'Public')],
       [['HLD', t('Target architecture, design choices, requirements', 'Architecture cible, choix de conception, exigences'), t('IT manager, engineers', 'Responsable IT, ingénieurs')],
        ['LLD', t('Interfaces, IP plan, tunnels, BGP, SD-WAN rules, policies', 'Interfaces, plan IP, tunnels, BGP, règles SD-WAN, politiques'), t('Engineers', 'Ingénieurs')],
        [t('Test report', 'Rapport de tests'), t('TC-01 to TC-10 with evidence (captures, outputs)', 'TC-01 à TC-10 avec preuves (captures, sorties)'), t('IT manager', 'Responsable IT')],
        [t('Cutover runbook', 'Procédure de bascule'), t('Timed steps, checks, rollback', 'Étapes chronométrées, vérifications, retour arrière'), t('Engineers, technicians', 'Ingénieurs, techniciens')],
        [t('Operations guide', 'Guide d’exploitation'), t('Daily checks, alerts, troubleshooting table', 'Contrôles quotidiens, alertes, tableau de dépannage'), 'NOC'],
        [t('As-built', 'Dossier final'), t('Final configs from FortiManager, diagrams', 'Configs finales depuis FortiManager, schémas'), t('All', 'Tous')]])}""")

    ORDER = ["overview", "scope", "asis", "requirements", "architecture", "lld", "design", "ipsec", "rules", "routing", "qos", "security", "config",
             "implementation", "migration", "risks", "tests", "validation", "monitoring", "lessons", "operations", "troubleshooting", "deliverables"]
    sections = [
        ("overview", t("Context", "Contexte"), f"""
<h2>{t('Context &amp; objectives', 'Contexte &amp; objectifs')}</h2>
{note(t('Configurations are sanitised and simplified for publication. Failover times are <strong>lab measurements</strong> taken in EVE-NG with FortiGate 7.4 VMs.',
        'Les configurations sont anonymisées et simplifiées pour publication. Les temps de bascule sont des <strong>mesures de lab</strong> réalisées sous EVE-NG avec des VM FortiGate 7.4.'))}
<p>{t('The company connected its sites with a legacy WAN: MPLS plus static routes. When a link failed, traffic stayed black-holed until the static route was changed, typically <strong>3 to 5 minutes</strong>. There was no visibility per application and part of the MPLS traffic was unencrypted.',
      'L’entreprise reliait ses sites par un WAN historique : MPLS et routes statiques. En cas de panne, le trafic restait bloqué jusqu’à la modification de la route statique, soit <strong>3 à 5 minutes</strong>. Aucune visibilité par application, et une partie du trafic MPLS circulait en clair.')}</p>
<h3>{t('Objectives', 'Objectifs')}</h3>
{bullets([t('Faster, automatic failover between links.', 'Une bascule rapide et automatique entre les liens.'),
          t('Application-aware steering (VoIP, bulk data, business apps).', 'Une orientation du trafic par application (VoIP, gros volumes, applications métier).'),
          t('Encrypt all intersite traffic, replacing clear-text MPLS segments.', 'Chiffrer tout le trafic inter-sites, à la place des segments MPLS en clair.'),
          t('Reduce bandwidth cost by sending bulk traffic over a cheaper second ISP.', 'Réduire les coûts en envoyant les gros volumes sur un second FAI moins cher.'),
          t('Central management and logs (FortiManager, FortiAnalyzer).', 'Gestion et journaux centralisés (FortiManager, FortiAnalyzer).')])}"""),
        ("architecture", "Architecture", f"""
<h2>Architecture</h2>
<p>{t('A <strong>hub-and-spoke</strong> overlay: the HQ FortiGate is the hub, each branch is a spoke with <strong>two IPsec tunnels</strong> to HQ, one per ISP. BGP runs over each tunnel, so routing follows tunnel health; OSPF carries the routes into each LAN.',
      'Un overlay <strong>en étoile</strong> : le FortiGate du siège est le hub, chaque agence est un spoke avec <strong>deux tunnels IPsec</strong> vers le siège, un par FAI. BGP tourne dans chaque tunnel, le routage suit donc l’état des tunnels ; OSPF propage les routes dans chaque LAN.')}</p>
{topo}
{table([t('Site', 'Site'), t('Device', 'Équipement'), t('Role', 'Rôle'), 'ISP-1 / ISP-2', 'AS', 'LAN'],
       [['HQ', 'FG-200E', t('SD-WAN hub', 'Hub SD-WAN'), '100 / 50 Mb/s', '65001', '10.1.0.0/16'],
        ['Site A', 'FG-100F', 'Spoke', '50 / 30 Mb/s', '65002', '10.2.0.0/16'],
        ['Site B', 'FG-100F', 'Spoke', '50 / 30 Mb/s', '65003', '10.3.0.0/16'],
        ['Site C', 'FG-60F', 'Spoke', '20 / 20 Mb/s', '65004', '10.4.0.0/16']])}
<h3>{t('Overlay addressing (Site A example)', 'Adressage overlay (exemple site A)')}</h3>
{table([t('Tunnel', 'Tunnel'), t('Subnet', 'Sous-réseau'), 'HQ', 'Spoke', t('BGP preference', 'Préférence BGP')],
       [['HQ-ISP1', '10.255.1.0/30', '.1', '.2', 'local-pref 200 (' + t('preferred', 'préféré') + ')'],
        ['HQ-ISP2', '10.255.2.0/30', '.1', '.2', 'local-pref 100 (' + t('backup', 'secours') + ')']])}"""),
        ("design", t("Design choices", "Choix de conception"), f"""
<h2>{t('Design choices', 'Choix de conception')}</h2>
{dcards([(t('why hub-and-spoke', 'pourquoi en étoile'), t('Central inspection', 'Inspection centralisée'), t('All spoke internet traffic is backhauled through HQ for IPS and application control. One policy point, one log source.', 'Tout le trafic internet des agences repasse par le siège pour l’IPS et le contrôle applicatif : un seul point de politique, une seule source de logs.')),
          (t('why BGP over IPsec', 'pourquoi BGP sur IPsec'), t('Dynamic routing per tunnel', 'Routage dynamique par tunnel'), t('A failed tunnel withdraws its routes on its own. No static routes to update, and new sites only need a new neighbor.', 'Un tunnel tombé retire ses routes tout seul. Aucune route statique à modifier, et un nouveau site ne demande qu’un voisin de plus.')),
          (t('why SLA probes', 'pourquoi des sondes SLA'), t('Performance, not just link state', 'La performance, pas seulement l’état du lien'), t('A link can be up but unusable. Probes measure latency, jitter and loss, and steer each application to the link that meets its SLA.', 'Un lien peut être actif mais inutilisable. Les sondes mesurent latence, gigue et perte, et orientent chaque application vers le lien qui respecte son SLA.')),
          (t('why BFD', 'pourquoi BFD'), t('Stable BGP on small links', 'BGP stable sur les petits liens'), t('Short BGP timers caused flaps on 20 Mb/s links. BFD detects failures fast while BGP keeps conservative 10 s / 30 s timers.', 'Des timers BGP courts provoquaient des flaps sur les liens 20 Mb/s. BFD détecte vite les pannes, BGP garde des timers prudents de 10 s / 30 s.'))])}"""),
        ("implementation", t("Implementation", "Mise en œuvre"), f"""
<h2>{t('Implementation', 'Mise en œuvre')}</h2>
{steps([(t('Audit &amp; baseline', 'Audit &amp; état des lieux'), t('Documented peering, routing policies and latency per site. Root causes: static-route failover and no application-aware steering.', 'Documentation des peerings, politiques de routage et latences par site. Causes identifiées : bascule par routes statiques et aucune orientation applicative.')),
        (t('Full replica in EVE-NG', 'Maquette complète sous EVE-NG'), t('Four FortiGate 7.4 VMs (2 vCPU / 2 GB each) on a 32 GB host. Every rule and failure case was tested here first.', 'Quatre VM FortiGate 7.4 (2 vCPU / 2 Go chacune) sur un hôte de 32 Go. Chaque règle et chaque scénario de panne y a d’abord été testé.')),
        (t('IPsec provisioning', 'Déploiement IPsec'), t('IKEv2, AES-256 / SHA-256, DH group 14 with PFS, DPD. Two route-based tunnels per spoke, BGP on each.', 'IKEv2, AES-256 / SHA-256, groupe DH 14 avec PFS, DPD. Deux tunnels route-based par agence, BGP sur chacun.')),
        (t('SD-WAN rules &amp; SLA probes', 'Règles SD-WAN &amp; sondes SLA'), t('VoIP prefers ISP-1, bulk data goes to ISP-2, business apps take the lowest-latency member.', 'La VoIP préfère ISP-1, les gros volumes passent par ISP-2, les applications métier prennent le membre à plus faible latence.')),
        (t('FortiManager push &amp; cutover', 'Déploiement FortiManager &amp; bascule'), t('HQ first, in a Saturday 02:00–06:00 window with a rollback snapshot. Spokes on following nights, about 45 minutes each, watched in PRTG.', 'Le siège d’abord, un samedi entre 02h00 et 06h00 avec un snapshot de retour arrière. Les agences les nuits suivantes, environ 45 minutes chacune, sous surveillance PRTG.')),
        (t('Stabilisation &amp; handover', 'Stabilisation &amp; passation'), t('One week of parallel PRTG / FortiAnalyzer monitoring, SLA threshold tuning, then runbooks handed to operations.', 'Une semaine de supervision PRTG / FortiAnalyzer en parallèle, ajustement des seuils SLA, puis remise des procédures à l’exploitation.'))])}"""),
        ("config", "Configuration", f"""
<h2>{t('Key configuration', 'Configuration clé')}</h2>
<h3>{t('SD-WAN members, SLA probe and VoIP rule (spoke)', 'Membres SD-WAN, sonde SLA et règle VoIP (agence)')}</h3>
{code('FortiOS 7.4 · FG-SITE-A', '''
config system sdwan
    set status enable
    config zone
        edit "SDWAN-ZONE"
        next
    end
    config members
        edit 1
            set interface "HQ-ISP1"
            set zone "SDWAN-ZONE"
        next
        edit 2
            set interface "HQ-ISP2"
            set zone "SDWAN-ZONE"
        next
    end
    config health-check
        edit "SLA-VOIP"
            set server "10.1.0.10"
            set interval 500
            set failtime 3
            set recoverytime 5
            set members 1 2
            config sla
                edit 1
                    set latency-threshold 100
                    set jitter-threshold 20
                    set packetloss-threshold 2
                next
            end
        next
    end
    config service
        edit 1
            set name "VoIP-Preferred-ISP1"
            set mode sla
            set dst "VOIP-SERVERS"
            config sla
                edit "SLA-VOIP"
                    set id 1
                next
            end
            set priority-members 1 2
        next
    end
end''')}
<h3>{t('IPsec tunnel to HQ over ISP-1', 'Tunnel IPsec vers le siège via ISP-1')}</h3>
{code('FortiOS 7.4 · FG-SITE-A', '''
config vpn ipsec phase1-interface
    edit "HQ-ISP1"
        set interface "wan1"
        set ike-version 2
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 203.0.113.1
        set dpd on-idle
        set dpd-retrycount 3
        set dpd-retryinterval 5
        set psksecret ENC ********
    next
end
config vpn ipsec phase2-interface
    edit "HQ-ISP1-P2"
        set phase1name "HQ-ISP1"
        set proposal aes256-sha256
        set pfs enable
        set dhgrp 14
        set keylifeseconds 3600
    next
end
config system interface
    edit "HQ-ISP1"
        set ip 10.255.1.2 255.255.255.255
        set remote-ip 10.255.1.1 255.255.255.252
    next
end''')}
<h3>{t('BGP: prefer ISP-1, BFD for fast detection, redistribute into OSPF', 'BGP : préférer ISP-1, BFD pour la détection rapide, redistribution dans OSPF')}</h3>
{code('FortiOS 7.4 · FG-SITE-A', '''
config router route-map
    edit "RM-ISP1-IN"
        config rule
            edit 1
                set set-local-preference 200
            next
        end
    next
    edit "RM-ISP2-IN"
        config rule
            edit 1
                set set-local-preference 100
            next
        end
    next
end
config router bgp
    set as 65002
    set router-id 10.2.255.1
    set keepalive-timer 10
    set holdtime-timer 30
    config neighbor
        edit "10.255.1.1"
            set remote-as 65001
            set route-map-in "RM-ISP1-IN"
            set soft-reconfiguration enable
            set bfd enable
        next
        edit "10.255.2.1"
            set remote-as 65001
            set route-map-in "RM-ISP2-IN"
            set soft-reconfiguration enable
            set bfd enable
        next
    end
    config network
        edit 1
            set prefix 10.2.0.0 255.255.0.0
        next
    end
end
config router ospf
    config redistribute "bgp"
        set status enable
        set metric 20
        set metric-type 2
        set routemap "RM-TAG-BGP"
    end
end''')}
<p>{t('<code>local-preference</code> is applied <strong>inbound</strong> on the spoke, so it only influences the spoke’s own choice of path, which is exactly what we want. The route-map <code>RM-TAG-BGP</code> tags redistributed routes so they are never re-imported (see lessons learned).',
      'La <code>local-preference</code> est appliquée <strong>en entrée</strong> sur l’agence : elle n’influence que le choix de chemin de l’agence, ce qui est exactement l’objectif. La route-map <code>RM-TAG-BGP</code> marque les routes redistribuées pour qu’elles ne soient jamais réimportées (voir retours d’expérience).')}</p>"""),
        ("security", t("Security policy", "Politique de sécurité"), f"""
<h2>{t('Security policy', 'Politique de sécurité')}</h2>
<p>{t('Policies apply to the SD-WAN zone, not to individual tunnels, so a failover never needs a policy change. Anything not listed is denied by the implicit deny.',
      'Les politiques s’appliquent à la zone SD-WAN et non aux tunnels : une bascule ne nécessite donc aucun changement de politique. Tout ce qui n’est pas listé est bloqué par le refus implicite.')}</p>
{table([t('Flow', 'Flux'), t('Services', 'Services'), t('Inspection', 'Inspection'), t('Action', 'Action')],
       [[t('Site ↔ site (corporate)', 'Site ↔ site (métier)'), 'HTTPS, SMB, RDP', 'IPS', '<span style="color:var(--green)">allow</span>'],
        ['VoIP', 'SIP, RTP', t('none (latency)', 'aucune (latence)'), '<span style="color:var(--green)">allow</span>'],
        [t('HQ → Internet', 'Siège → Internet'), 'any', t('IPS + application control', 'IPS + contrôle applicatif'), '<span style="color:var(--green)">allow</span>'],
        [t('Spoke → Internet (via HQ)', 'Agence → Internet (via siège)'), 'HTTP, HTTPS', 'IPS', '<span style="color:var(--green)">allow</span>'],
        [t('Spoke → ISP directly', 'Agence → FAI en direct'), 'any', '—', '<span style="color:var(--red)">deny</span>'],
        [t('Unknown intersite', 'Inter-sites inconnu'), 'any', '—', '<span style="color:var(--red)">deny</span>']])}
<p>{t('FortiAnalyzer keeps session logs for <strong>90 days</strong>.', 'FortiAnalyzer conserve les journaux de session <strong>90 jours</strong>.')}</p>"""),
        ("validation", t("Validation", "Validation"), f"""
<h2>{t('Validation &amp; results', 'Validation &amp; résultats')}</h2>
<p>{t('Detection time is driven by the probe settings: <code>interval 500 ms × failtime 3 = 1.5 s</code>. The lab measurement matched that figure.',
      'Le temps de détection découle des réglages de sonde : <code>interval 500 ms × failtime 3 = 1,5 s</code>. La mesure en lab correspond à ce calcul.')}</p>
{ftl}
{bullets([t('<strong>Failover:</strong> from 3–5 minutes with static routes to about 1.5 s with SLA steering (lab).', '<strong>Bascule :</strong> de 3–5 minutes avec les routes statiques à environ 1,5 s avec l’orientation SLA (lab).'),
          t('<strong>Visibility:</strong> per-application traffic dashboards in FortiManager / FortiAnalyzer, where there were none before.', '<strong>Visibilité :</strong> tableaux de bord par application dans FortiManager / FortiAnalyzer, inexistants auparavant.'),
          t('<strong>Encryption:</strong> all intersite traffic now runs in IPsec tunnels.', '<strong>Chiffrement :</strong> tout le trafic inter-sites passe désormais dans des tunnels IPsec.'),
          t('<strong>Cutover:</strong> HQ plus three spokes migrated in maintenance windows with no reported production impact.', '<strong>Bascule en production :</strong> siège et trois agences migrés en fenêtres de maintenance, sans impact signalé sur la production.')])}"""),
        ("lessons", t("Lessons learned", "Retours d’expérience"), f"""
<h2>{t('Lessons learned', 'Retours d’expérience')}</h2>
{table([t('Problem', 'Problème'), t('Fix', 'Correction')],
       [[t('BGP flapping on the 20 Mb/s ISP-2 links', 'Flaps BGP sur les liens ISP-2 à 20 Mb/s'), t('Conservative timers (10 s / 30 s) plus BFD at 300 ms for fast detection.', 'Timers prudents (10 s / 30 s) et BFD à 300 ms pour la détection rapide.')],
        [t('OSPF ↔ BGP redistribution loop', 'Boucle de redistribution OSPF ↔ BGP'), t('Tag routes on redistribution and deny that tag on re-import.', 'Marquage des routes à la redistribution et refus de ce tag à la réimportation.')],
        [t('FortiManager push failures from config drift', 'Échecs de push FortiManager dus à la dérive de config'), t('Retrieve the device config before every push; resolve conflicts in a staging ADOM.', 'Récupérer la config de l’équipement avant chaque push ; résoudre les conflits dans un ADOM de préproduction.')],
        [t('Active VoIP calls dropped on failover', 'Appels VoIP coupés lors de la bascule'), t('SIP session helper on both tunnels and a 500 ms probe interval.', 'SIP session helper sur les deux tunnels et sondes toutes les 500 ms.')],
        [t('Asymmetric routing after cutover', 'Routage asymétrique après la bascule'), t('Zone-based policy routing keeps each session on one path.', 'Le routage par zone garde chaque session sur un seul chemin.')],
        [t('Lab ≠ production (PPPoE on ISP-1)', 'Lab ≠ production (PPPoE sur ISP-1)'), t('Production-specific FortiManager layer on top of the validated base template.', 'Une couche FortiManager propre à la production, au-dessus du modèle validé.')]])}"""),
        ("operations", t("Operations", "Exploitation"), f"""
<h2>{t('Day-2 operations', 'Exploitation au quotidien')}</h2>
{table([t('Command', 'Commande'), t('What it tells you', 'Ce qu’elle montre')],
       [['<code>diagnose sys sdwan health-check</code>', t('SLA probe status per member', 'État des sondes SLA par membre')],
        ['<code>diagnose sys sdwan service</code>', t('Which member each rule is using right now', 'Le membre utilisé par chaque règle à l’instant')],
        ['<code>diagnose sys sdwan member</code>', t('Member state after a failover', 'État des membres après une bascule')],
        ['<code>get router info bgp summary</code>', t('BGP neighbor state and prefixes received', 'État des voisins BGP et préfixes reçus')],
        ['<code>diagnose vpn tunnel list</code>', t('IPsec SAs, counters and DPD state', 'SA IPsec, compteurs et état DPD')]])}"""),
    ]
    have = {sid: (sid, lbl, html) for sid, lbl, html in sections}
    for k, (lbl, html) in X.items():
        have[k] = (k, lbl, html)
    return [have[k] for k in ORDER if k in have]


# ═════════════════════════ HYBRID CLOUD ═════════════════════════
def hybrid(x):
    t = x.t
    topo = topo_svg(
        [("LAN", "LAN 10.1.0.0/16", t("on-premises", "sur site"), 90, 140, "sw"),
         ("FG", "FG-HQ", "AS65001 · lo 10.1.255.1", 250, 140, "fw"),
         ("PR", "PRTG", t("monitoring", "supervision"), 250, 250, "sv"),
         ("AZ", "Azure VPN GW", "AS65515 · VpnGw1", 470, 60, "cl"),
         ("VN", "VNet hub", "10.100.0.0/16", 600, 60, "sw"),
         ("TG", "AWS TGW", "AS64512", 470, 220, "cl"),
         ("VP", "VPC", "10.200.0.0/16", 600, 220, "sw")],
        [("LAN", "FG", "", "h"), ("FG", "PR", "SNMP", ""), ("FG", "AZ", "IKEv2 + eBGP multihop", "t"),
         ("FG", "TG", t("2 tunnels + eBGP", "2 tunnels + eBGP"), "t"), ("AZ", "VN", "", ""), ("TG", "VP", "attach", "")],
        w=680, h=290,
        zones=[(400, 20, 270, 90, "Azure · France Central"), (400, 180, 270, 90, "AWS · eu-west-3")],
        caption=t("Route-based IPsec from one FortiGate to both clouds. BGP learns cloud prefixes dynamically; prefix lists stop any route leak.",
                  "IPsec route-based d’un seul FortiGate vers les deux clouds. BGP apprend dynamiquement les préfixes cloud ; des prefix-lists empêchent toute fuite de routes."))
    # ───────────── extra engineering detail ─────────────
    X = {}
    X["scope"] = (t("Lab scope", "Périmètre du lab"), f"""
<h2>{t('Lab scope &amp; environment', 'Périmètre &amp; environnement du lab')}</h2>
{table([t('Item', 'Élément'), t('Detail', 'Détail')],
       [[t('On-premises', 'Sur site'), t('FortiGate VM (FortiOS 7.4) with a public IP, shown here as 203.0.113.10', 'FortiGate VM (FortiOS 7.4) avec une IP publique, notée ici 203.0.113.10')],
        ['Azure', t('France Central · hub VNet · VPN Gateway VpnGw1 (route-based, BGP)', 'France Central · VNet hub · VPN Gateway VpnGw1 (route-based, BGP)')],
        ['AWS', t('eu-west-3 (Paris) · Transit Gateway · one VPC attached', 'eu-west-3 (Paris) · Transit Gateway · un VPC rattaché')],
        [t('Test workloads', 'Charges de test'), t('One small Linux VM in each cloud (ICMP, SSH, HTTPS)', 'Une petite VM Linux dans chaque cloud (ICMP, SSH, HTTPS)')],
        [t('Monitoring', 'Supervision'), t('PRTG on-premises', 'PRTG sur site')],
        [t('Cost control', 'Maîtrise des coûts'), t('Gateways and VPN connections deleted after each test session; everything rebuilt from the CLI commands below', 'Passerelles et connexions VPN supprimées après chaque session ; tout est reconstruit avec les commandes CLI ci-dessous')]])}""")

    X["requirements"] = (t("Requirements", "Exigences"), f"""
<h2>{t('Requirements', 'Exigences')}</h2>
{table(['ID', t('Requirement', 'Exigence'), t('How it is met', 'Comment elle est satisfaite')],
       [['REQ-01', t('Encrypted connectivity to both clouds', 'Connectivité chiffrée vers les deux clouds'), t('Route-based IKEv2 IPsec, AES-256 / SHA-256', 'IPsec IKEv2 route-based, AES-256 / SHA-256')],
        ['REQ-02', t('No static routes towards cloud prefixes', 'Aucune route statique vers les préfixes cloud'), t('eBGP with Azure (65515) and AWS (64512)', 'eBGP avec Azure (65515) et AWS (64512)')],
        ['REQ-03', t('New VNets / VPCs reachable without on-prem changes', 'Nouveaux VNet / VPC joignables sans modification sur site'), t('Prefix lists accept up to /24 inside each cloud block', 'Les prefix-lists acceptent jusqu’au /24 dans chaque bloc cloud')],
        ['REQ-04', t('The FortiGate must never become a transit between clouds', 'Le FortiGate ne doit jamais devenir un transit entre clouds'), t('Outbound prefix list: only 10.1.0.0/16 to each cloud', 'Prefix-list en sortie : uniquement 10.1.0.0/16 vers chaque cloud')],
        ['REQ-05', t('AWS link survives one tunnel failure', 'Le lien AWS survit à la perte d’un tunnel'), t('Two tunnels + ECMP', 'Deux tunnels + ECMP')],
        ['REQ-06', t('Only expected flows allowed', 'Seuls les flux attendus sont autorisés'), t('FortiGate policies + NSG / security groups', 'Politiques FortiGate + NSG / security groups')],
        ['REQ-07', t('One monitoring view', 'Une vue de supervision unique'), t('PRTG: tunnels, BGP, latency to each test VM', 'PRTG : tunnels, BGP, latence vers chaque VM de test')]])}""")

    X["addressing"] = (t("Addressing plan", "Plan d’adressage"), f"""
<h2>{t('Addressing &amp; ASN plan', 'Plan d’adressage &amp; ASN')}</h2>
{table([t('Domain', 'Domaine'), 'ASN', t('Prefix', 'Préfixe'), t('Subnets', 'Sous-réseaux'), t('BGP peer address', 'Adresse du pair BGP')],
       [[t('On-premises', 'Sur site'), '65001', '10.1.0.0/16', 'LAN 10.1.10.0/24 · loopback 10.1.255.1/32', '10.1.255.1 (lo-bgp)'],
        ['Azure', '65515', '10.100.0.0/16', 'GatewaySubnet 10.100.255.0/27 · workload 10.100.1.0/24', '10.100.255.30'],
        ['AWS', '64512', '10.200.0.0/16', 'workload 10.200.1.0/24', '169.254.10.1 · 169.254.11.1']])}
<h3>{t('Tunnels', 'Tunnels')}</h3>
{table([t('Tunnel', 'Tunnel'), t('Peer', 'Pair'), t('Inside addressing', 'Adressage interne'), 'FortiGate', t('Cloud side', 'Côté cloud')],
       [['TUN-AZ', 'Azure VPN GW', t('none (BGP from loopback)', 'aucun (BGP depuis la loopback)'), '10.1.255.1', '10.100.255.30'],
        ['TUN-AWS1', 'AWS tunnel 1', '169.254.10.0/30', '169.254.10.2', '169.254.10.1'],
        ['TUN-AWS2', 'AWS tunnel 2', '169.254.11.0/30', '169.254.11.2', '169.254.11.1']])}
{note(t('All three address blocks were chosen before anything was built. Overlapping on-prem and cloud ranges is the most common reason hybrid projects get stuck, and it cannot be fixed later without renumbering.', 'Les trois blocs d’adresses ont été choisis avant toute construction. Un chevauchement entre site et cloud est la cause la plus fréquente de blocage des projets hybrides, et il ne se corrige pas ensuite sans renumérotation.'))}""")

    X["routing"] = (t("Routing design", "Conception du routage"), f"""
<h2>{t('Routing design: who learns what', 'Conception du routage : qui apprend quoi')}</h2>
{table([t('Router', 'Routeur'), t('Advertises', 'Annonce'), t('Accepts', 'Accepte'), t('Result', 'Résultat')],
       [['FG-HQ → Azure', '10.1.0.0/16', '10.100.0.0/16 le 24', t('Azure VMs reach on-prem', 'Les VM Azure joignent le site')],
        ['FG-HQ → AWS (×2)', '10.1.0.0/16', '10.200.0.0/16 le 24', t('AWS VMs reach on-prem, over both tunnels', 'Les VM AWS joignent le site, sur les deux tunnels')],
        ['Azure → FG-HQ', t('VNet + peered VNets', 'VNet + VNet appairés'), '—', t('Learned automatically', 'Appris automatiquement')],
        ['AWS TGW → FG-HQ', t('All propagated VPC routes', 'Toutes les routes VPC propagées'), '—', t('Learned automatically', 'Appris automatiquement')],
        [t('Azure ↔ AWS', 'Azure ↔ AWS'), '—', '—', t('<strong>No route</strong>: neither cloud learns the other', '<strong>Aucune route</strong> : aucun cloud n’apprend l’autre')]])}
<p>{t('Without the outbound prefix list, the FortiGate would re-advertise AWS prefixes to Azure (and the reverse), quietly turning the on-prem firewall into a cloud-to-cloud transit. That is a security and a cost problem.', 'Sans la prefix-list en sortie, le FortiGate réannoncerait les préfixes AWS vers Azure (et inversement), transformant discrètement le pare-feu du site en transit entre clouds. C’est un problème de sécurité et de coût.')}</p>""")

    X["ipsec"] = (t("IPsec parameters", "Paramètres IPsec"), f"""
<h2>{t('IPsec parameters per cloud', 'Paramètres IPsec par cloud')}</h2>
{table([t('Parameter', 'Paramètre'), 'Azure', 'AWS', t('Why', 'Pourquoi')],
       [['IKE', 'v2', 'v2', t('Same behaviour on both sides', 'Même comportement des deux côtés')],
        [t('Phase 1', 'Phase 1'), 'AES-256 / SHA-256 / DH14', 'AES-256 / SHA-256 / DH14', t('Supported by both clouds and FortiOS', 'Supporté par les deux clouds et FortiOS')],
        [t('Phase 2', 'Phase 2'), 'AES-256 / SHA-256 / PFS 2048', 'AES-256 / SHA-256 / PFS DH14', t('Forward secrecy for data keys', 'Confidentialité persistante des clés de données')],
        [t('Lifetimes', 'Durées de vie'), 'P1 28 800 s · P2 3 600 s', 'P1 28 800 s · P2 3 600 s', t('Aligned to cloud defaults to avoid rekey mismatches', 'Alignées sur les valeurs cloud pour éviter les décalages de renouvellement')],
        [t('Azure policy', 'Politique Azure'), t('Custom IPsec policy on the connection', 'Politique IPsec personnalisée sur la connexion'), '—', t('Azure’s default proposals list is broad; pinning one removes guesswork', 'La liste par défaut d’Azure est large ; en fixer une seule évite les surprises')],
        ['DPD', t('on-idle', 'on-idle'), t('on-idle (AWS also probes)', 'on-idle (AWS sonde aussi)'), t('Detect a dead peer even without BGP', 'Détecter un pair mort même sans BGP')]])}""")

    X["ipseccfg"] = (t("Tunnel config", "Config des tunnels"), f"""
<h2>{t('Tunnel configuration', 'Configuration des tunnels')}</h2>
<h3>{t('Azure: pin the IPsec policy', 'Azure : fixer la politique IPsec')}</h3>
{code('az cli', '''
az network vpn-connection ipsec-policy add -g rg-hybrid --connection-name cn-onprem \\
  --ike-encryption AES256 --ike-integrity SHA256 --dh-group DHGroup14 \\
  --ipsec-encryption AES256 --ipsec-integrity SHA256 --pfs-group PFS2048 \\
  --sa-lifetime 3600 --sa-max-size 102400000''')}
<h3>{t('FortiGate: Azure tunnel and the route to Azure’s BGP peer', 'FortiGate : tunnel Azure et route vers le pair BGP d’Azure')}</h3>
{code('FortiOS 7.4 · FG-HQ', '''
config vpn ipsec phase1-interface
    edit "TUN-AZ"
        set interface "wan1"
        set ike-version 2
        set proposal aes256-sha256
        set dhgrp 14
        set keylife 28800
        set remote-gw 198.51.100.20
        set psksecret ENC ********
    next
end
config vpn ipsec phase2-interface
    edit "TUN-AZ-P2"
        set phase1name "TUN-AZ"
        set proposal aes256-sha256
        set pfs enable
        set dhgrp 14
        set keylifeseconds 3600
    next
end
config router static
    edit 10
        set dst 10.100.255.30 255.255.255.255
        set device "TUN-AZ"
        set comment "Azure BGP peer, required for eBGP multihop"
    next
end''')}
<h3>{t('FortiGate: AWS tunnel 1 (tunnel 2 is identical with .11)', 'FortiGate : tunnel AWS 1 (le tunnel 2 est identique avec .11)')}</h3>
{code('FortiOS 7.4 · FG-HQ', '''
config vpn ipsec phase1-interface
    edit "TUN-AWS1"
        set interface "wan1"
        set ike-version 2
        set proposal aes256-sha256
        set dhgrp 14
        set keylife 28800
        set remote-gw 192.0.2.41
        set dpd on-idle
        set psksecret ENC ********
    next
end
config system interface
    edit "TUN-AWS1"
        set ip 169.254.10.2 255.255.255.255
        set remote-ip 169.254.10.1 255.255.255.252
        set tcp-mss 1379
    next
    edit "TUN-AZ"
        set tcp-mss 1350
    next
end''')}
{note(t('Public IPs of the cloud gateways (198.51.100.20, 192.0.2.41) are documentation addresses. Real values come from <code>az network public-ip show</code> and the AWS VPN configuration file.', 'Les IP publiques des passerelles cloud (198.51.100.20, 192.0.2.41) sont des adresses de documentation. Les vraies valeurs viennent de <code>az network public-ip show</code> et du fichier de configuration VPN d’AWS.'))}""")

    X["security"] = (t("Security policy", "Politique de sécurité"), f"""
<h2>{t('Security policy, both sides', 'Politique de sécurité, des deux côtés')}</h2>
{table([t('Flow', 'Flux'), t('Services', 'Services'), t('Where it is enforced', 'Où c’est appliqué'), t('Action', 'Action')],
       [[t('On-prem admins → cloud VMs', 'Admins sur site → VM cloud'), 'SSH, RDP', t('FortiGate policy + NSG / SG source 10.1.10.0/24', 'Politique FortiGate + NSG / SG source 10.1.10.0/24'), '<span style="color:var(--green)">allow</span>'],
        [t('On-prem users → cloud apps', 'Utilisateurs sur site → applis cloud'), 'HTTPS', t('FortiGate policy with IPS', 'Politique FortiGate avec IPS'), '<span style="color:var(--green)">allow</span>'],
        [t('Cloud → on-prem monitoring', 'Cloud → supervision sur site'), 'SNMP, ICMP', t('FortiGate policy, PRTG only', 'Politique FortiGate, PRTG uniquement'), '<span style="color:var(--green)">allow</span>'],
        [t('Azure ↔ AWS', 'Azure ↔ AWS'), 'any', t('No route + explicit deny between cloud zones', 'Aucune route + refus explicite entre zones cloud'), '<span style="color:var(--red)">deny</span>'],
        [t('Anything else', 'Tout le reste'), 'any', t('Implicit deny, logged', 'Refus implicite, journalisé'), '<span style="color:var(--red)">deny</span>']])}
<p>{t('The tunnel interfaces sit in two zones, <code>CLOUD-AZ</code> and <code>CLOUD-AWS</code>, so policies stay readable and a new tunnel inherits the right rules.', 'Les interfaces tunnel sont dans deux zones, <code>CLOUD-AZ</code> et <code>CLOUD-AWS</code> : les politiques restent lisibles et un nouveau tunnel hérite des bonnes règles.')}</p>""")

    X["mtu"] = (t("MTU / MSS", "MTU / MSS"), f"""
<h2>{t('MTU and MSS: avoiding silent drops', 'MTU et MSS : éviter les pertes silencieuses')}</h2>
{table([t('Path', 'Chemin'), t('Overhead', 'Surcharge'), t('Effective MTU', 'MTU effective'), t('TCP MSS set', 'MSS TCP fixé')],
       [['→ Azure', t('IPsec ESP (AES-256, SHA-256) + IP', 'IPsec ESP (AES-256, SHA-256) + IP'), '≈ 1 400', '1350 (' + t('Azure guidance', 'recommandation Azure') + ')'],
        ['→ AWS', t('IPsec ESP + NAT-T when needed', 'IPsec ESP + NAT-T si besoin'), '≈ 1 419', '1379 (' + t('AWS guidance', 'recommandation AWS') + ')']])}
<p>{t('Symptom without it: ping and SSH work, but HTTPS pages hang and file copies stall. Test with <code>ping -M do -s 1372</code> from a Linux VM: it must pass, while 1500 must fail cleanly.', 'Symptôme sans réglage : ping et SSH fonctionnent, mais les pages HTTPS restent bloquées et les copies de fichiers s’arrêtent. Test avec <code>ping -M do -s 1372</code> depuis une VM Linux : il doit passer, et 1500 doit échouer proprement.')}</p>""")

    X["outputs"] = (t("Verification outputs", "Sorties de vérification"), f"""
<h2>{t('What the verification looks like', 'À quoi ressemble la vérification')}</h2>
{code('FG-HQ · BGP neighbors', '''
FG-HQ # get router info bgp summary
BGP router identifier 10.1.255.1, local AS number 65001
Neighbor        V   AS  MsgRcvd MsgSent  Up/Down  State/PfxRcd
10.100.255.30   4 65515     312     318  02:14:37            1
169.254.10.1    4 64512     287     290  02:13:52            1
169.254.11.1    4 64512     287     289  02:13:49            1
Total number of neighbors 3''')}
{code('FG-HQ · routes learned from the clouds', '''
FG-HQ # get router info routing-table bgp
B   10.100.0.0/16 [20/0] via 10.100.255.30 (recursive via TUN-AZ), 02:14:31
B   10.200.0.0/16 [20/100] via 169.254.10.1, TUN-AWS1, 02:13:47
                  [20/100] via 169.254.11.1, TUN-AWS2, 02:13:47''')}
{code('Azure · BGP peer status', '''
$ az network vnet-gateway list-bgp-peer-status -g rg-hybrid -n vgw-hub -o table
Neighbor       ASN    State      ConnectedDuration  RoutesReceived
-------------  -----  ---------  -----------------  --------------
10.1.255.1     65001  Connected  02:14:52           1''')}
{code('AWS · tunnel telemetry', '''
$ aws ec2 describe-vpn-connections --query "VpnConnections[0].VgwTelemetry[].[OutsideIpAddress,Status,AcceptedRouteCount]" --output table
|  192.0.2.41  |  UP  |  1  |
|  192.0.2.42  |  UP  |  1  |''')}""")

    X["failures"] = (t("Failure scenarios", "Scénarios de panne"), f"""
<h2>{t('Failure scenarios tested', 'Scénarios de panne testés')}</h2>
{table([t('Failure', 'Panne'), t('What happens', 'Ce qui se passe'), t('Impact', 'Impact')],
       [[t('AWS tunnel 1 down', 'Tunnel AWS 1 coupé'), t('BGP on tunnel 1 drops; ECMP keeps tunnel 2', 'Le BGP du tunnel 1 tombe ; l’ECMP garde le tunnel 2'), t('A few seconds of loss for flows on tunnel 1 only', 'Quelques secondes de perte pour les flux du tunnel 1 seulement')],
        [t('Azure connection down', 'Connexion Azure coupée'), t('Azure routes withdrawn; AWS unaffected', 'Routes Azure retirées ; AWS non affecté'), t('Azure unreachable until restored', 'Azure injoignable jusqu’au rétablissement')],
        [t('Azure gateway maintenance', 'Maintenance de la passerelle Azure'), t('Active-standby gateway fails over inside Azure', 'La passerelle actif-passif bascule dans Azure'), t('Tens of seconds of loss; active-active recommended in production', 'Quelques dizaines de secondes de perte ; actif-actif recommandé en production')],
        [t('On-prem internet link down', 'Lien internet du site coupé'), t('All tunnels down', 'Tous les tunnels tombent'), t('Both clouds unreachable: production needs a second ISP (see the SD-WAN project)', 'Les deux clouds injoignables : la production demande un second FAI (voir le projet SD-WAN)')],
        [t('A wrong route injected in AWS (0.0.0.0/0)', 'Mauvaise route injectée dans AWS (0.0.0.0/0)'), t('Rejected by PL-AWS-IN', 'Rejetée par PL-AWS-IN'), t('None', 'Aucun')]])}""")

    X["monitoring"] = (t("Monitoring", "Supervision"), f"""
<h2>{t('Monitoring from one place', 'Supervision depuis un seul endroit')}</h2>
{table([t('What', 'Quoi'), t('Where', 'Où'), t('Alert', 'Alerte')],
       [[t('BGP session state (×3)', 'État des sessions BGP (×3)'), t('PRTG SNMP on FG-HQ', 'PRTG SNMP sur FG-HQ'), t('Down &gt; 60 s', 'Tombée &gt; 60 s')],
        [t('Latency to each test VM', 'Latence vers chaque VM de test'), t('PRTG ping sensors', 'Capteurs ping PRTG'), '&gt; 60 ms ' + t('or loss', 'ou pertes')],
        [t('Tunnel traffic', 'Trafic des tunnels'), t('PRTG interface sensors on TUN-*', 'Capteurs d’interface PRTG sur TUN-*'), t('Unusual drop to zero', 'Chute anormale à zéro')],
        [t('Azure side', 'Côté Azure'), t('Azure Monitor: BGP peer status, tunnel bandwidth', 'Azure Monitor : état du pair BGP, bande passante du tunnel'), t('Peer not connected', 'Pair non connecté')],
        [t('AWS side', 'Côté AWS'), t('CloudWatch: TunnelState per tunnel', 'CloudWatch : TunnelState par tunnel'), t('TunnelState = 0', 'TunnelState = 0')]])}""")

    X["scale"] = (t("Growing it", "Faire évoluer"), f"""
<h2>{t('Adding workloads later', 'Ajouter des charges plus tard')}</h2>
{table([t('Change', 'Changement'), t('Cloud side', 'Côté cloud'), t('On-prem side', 'Côté site')],
       [[t('New Azure spoke VNet', 'Nouveau VNet spoke Azure'), t('Peer to the hub with gateway transit', 'Appairage au hub avec transit par passerelle'), t('Nothing: learned by BGP (inside 10.100.0.0/16)', 'Rien : appris par BGP (dans 10.100.0.0/16)')],
        [t('New AWS VPC', 'Nouveau VPC AWS'), t('Attach to the TGW, propagation on', 'Rattachement au TGW, propagation active'), t('Nothing: learned by BGP (inside 10.200.0.0/16)', 'Rien : appris par BGP (dans 10.200.0.0/16)')],
        [t('Prefix outside the planned block', 'Préfixe hors du bloc prévu'), '—', t('Must be added to the prefix list on purpose', 'Doit être ajouté volontairement à la prefix-list')]])}""")

    X["lessons"] = (t("Lessons learned", "Retours d’expérience"), f"""
<h2>{t('Lessons learned', 'Retours d’expérience')}</h2>
{table([t('Lesson', 'Leçon'), t('Detail', 'Détail')],
       [[t('BGP to Azure needs a route first', 'BGP vers Azure a d’abord besoin d’une route'), t('The /32 static route to Azure’s BGP IP through the tunnel is easy to forget; without it the session stays Idle.', 'La route statique /32 vers l’IP BGP d’Azure via le tunnel s’oublie facilement ; sans elle la session reste Idle.')],
        [t('Pin the IPsec policy', 'Fixer la politique IPsec'), t('Letting Azure negotiate from its default list worked, but rekeys were unpredictable. A custom policy made both sides identical.', 'Laisser Azure négocier depuis sa liste par défaut fonctionnait, mais les renouvellements étaient imprévisibles. Une politique fixe a rendu les deux côtés identiques.')],
        [t('Filter in both directions from day one', 'Filtrer dans les deux sens dès le premier jour'), t('The transit between clouds appeared in the lab before the outbound filter was added.', 'Le transit entre clouds est apparu en lab avant l’ajout du filtre en sortie.')],
        [t('Script the build', 'Scripter la construction'), t('Rebuilding from CLI commands made it cheap to tear everything down between sessions.', 'Reconstruire à partir de commandes CLI a permis de tout supprimer entre les sessions à moindre coût.')]])}""")

    ORDER = ["overview", "scope", "requirements", "architecture", "addressing", "design", "routing", "ipsec", "implementation", "config", "ipseccfg",
             "security", "mtu", "validation", "outputs", "failures", "monitoring", "scale", "considerations", "lessons"]
    sections = [
        ("overview", t("Context", "Contexte"), f"""
<h2>{t('Context &amp; objectives', 'Contexte &amp; objectifs')}</h2>
{note(t('Lab project. Addressing, ASNs and IPs are lab values (documentation ranges for public IPs). Pre-shared keys are redacted.',
        'Projet de lab. Adressage, ASN et IP sont des valeurs de lab (plages de documentation pour les IP publiques). Les clés pré-partagées sont masquées.'))}
<p>{t('Most companies end up with workloads in more than one cloud. The goal of this lab was to connect one on-premises site to <strong>Azure and AWS at the same time</strong>, the way an enterprise would: encrypted, dynamically routed, filtered and monitored from one place.',
      'La plupart des entreprises finissent avec des charges dans plusieurs clouds. L’objectif de ce lab : relier un site local à <strong>Azure et AWS en même temps</strong>, comme le ferait une entreprise : chiffré, routé dynamiquement, filtré et supervisé depuis un seul endroit.')}</p>
{bullets([t('Route-based IPsec (IKEv2) from a FortiGate to Azure VPN Gateway and AWS Transit Gateway.', 'IPsec route-based (IKEv2) d’un FortiGate vers Azure VPN Gateway et AWS Transit Gateway.'),
          t('BGP everywhere: no static routes towards the cloud, new VNets / VPCs appear automatically.', 'BGP partout : aucune route statique vers le cloud, les nouveaux VNet / VPC apparaissent automatiquement.'),
          t('Strict filtering: on-prem advertises only its LAN, accepts only the expected cloud prefixes.', 'Filtrage strict : le site n’annonce que son LAN et n’accepte que les préfixes cloud attendus.'),
          t('One monitoring view (PRTG) for tunnels, BGP sessions and end-to-end latency.', 'Une seule vue de supervision (PRTG) pour les tunnels, les sessions BGP et la latence de bout en bout.')])}"""),
        ("architecture", "Architecture", f"""
<h2>Architecture</h2>
{topo}
{table([t('Element', 'Élément'), 'ASN', t('Prefix / address', 'Préfixe / adresse'), t('Notes', 'Remarques')],
       [['FG-HQ', '65001', '10.1.0.0/16 · BGP lo 10.1.255.1', t('Public IP 203.0.113.10', 'IP publique 203.0.113.10')],
        ['Azure VPN Gateway', '65515', 'VNet 10.100.0.0/16 · GatewaySubnet 10.100.255.0/27', t('Route-based, BGP enabled', 'Route-based, BGP activé')],
        ['AWS Transit Gateway', '64512', 'VPC 10.200.0.0/16', t('Inside CIDRs 169.254.10.0/30 and 169.254.11.0/30', 'Inside CIDR 169.254.10.0/30 et 169.254.11.0/30')]])}"""),
        ("design", t("Design choices", "Choix de conception"), f"""
<h2>{t('Design choices', 'Choix de conception')}</h2>
{dcards([(t('route-based, not policy-based', 'route-based plutôt que policy-based'), t('Tunnels as interfaces', 'Tunnels vus comme des interfaces'), t('Routing decides what goes into a tunnel, so BGP, SD-WAN and firewall policies all work on top of it.', 'C’est le routage qui décide de ce qui entre dans un tunnel : BGP, SD-WAN et politiques de pare-feu fonctionnent par-dessus.')),
          (t('Transit Gateway, not a VGW', 'Transit Gateway plutôt qu’un VGW'), t('Scales to many VPCs', 'Passe à l’échelle sur plusieurs VPC'), t('One VPN attachment serves every VPC attached to the TGW. Propagation fills the TGW route table automatically.', 'Une seule attache VPN sert tous les VPC rattachés au TGW. La propagation remplit automatiquement sa table de routage.')),
          (t('prefix lists in &amp; out', 'prefix-lists en entrée et en sortie'), t('No route leaks', 'Aucune fuite de routes'), t('Without filters, the FortiGate could re-advertise AWS routes to Azure and become an unplanned transit between clouds.', 'Sans filtre, le FortiGate pourrait réannoncer les routes AWS vers Azure et devenir un transit imprévu entre clouds.')),
          (t('MSS clamping', 'Ajustement du MSS'), t('No silent drops', 'Pas de pertes silencieuses'), t('IPsec overhead lowers the usable MTU. TCP MSS is clamped on each tunnel (1350 towards Azure, 1379 towards AWS) to avoid fragmentation issues.', 'L’en-tête IPsec réduit la MTU utile. Le MSS TCP est fixé sur chaque tunnel (1350 vers Azure, 1379 vers AWS) pour éviter les problèmes de fragmentation.'))])}"""),
        ("implementation", t("Implementation", "Mise en œuvre"), f"""
<h2>{t('Implementation', 'Mise en œuvre')}</h2>
{steps([(t('Plan addressing &amp; ASNs', 'Plan d’adressage &amp; ASN'), t('Non-overlapping prefixes for on-prem, Azure and AWS; private ASNs per domain (65001, 65515, 64512).', 'Préfixes sans chevauchement entre site, Azure et AWS ; ASN privés par domaine (65001, 65515, 64512).')),
        (t('Azure side', 'Côté Azure'), t('VNet with GatewaySubnet, route-based VPN Gateway with BGP, a Local Network Gateway describing the FortiGate, then the connection.', 'VNet avec GatewaySubnet, VPN Gateway route-based avec BGP, Local Network Gateway décrivant le FortiGate, puis la connexion.')),
        (t('AWS side', 'Côté AWS'), t('Transit Gateway, VPC attachment, Customer Gateway (FortiGate public IP + ASN) and a Site-to-Site VPN attached to the TGW: two tunnels.', 'Transit Gateway, attache VPC, Customer Gateway (IP publique + ASN du FortiGate) et VPN Site-to-Site attaché au TGW : deux tunnels.')),
        (t('FortiGate side', 'Côté FortiGate'), t('Three IPsec interfaces, three BGP neighbors, prefix lists, firewall policies with MSS clamping.', 'Trois interfaces IPsec, trois voisins BGP, prefix-lists, politiques de pare-feu avec ajustement du MSS.')),
        (t('Monitoring', 'Supervision'), t('PRTG sensors for tunnel status, BGP state and ping latency to a test VM in each cloud.', 'Capteurs PRTG pour l’état des tunnels, des sessions BGP et la latence vers une VM de test dans chaque cloud.'))])}"""),
        ("config", "Configuration", f"""
<h2>{t('Key configuration', 'Configuration clé')}</h2>
<h3>Azure (CLI)</h3>
{code('az cli', '''
# Route-based VPN gateway with BGP (ASN 65515)
az network vnet-gateway create -g rg-hybrid -n vgw-hub \\
  --vnet vnet-hub --public-ip-addresses pip-vgw \\
  --gateway-type Vpn --vpn-type RouteBased --sku VpnGw1 --asn 65515

# The FortiGate, seen from Azure
az network local-gateway create -g rg-hybrid -n lng-onprem \\
  --gateway-ip-address 203.0.113.10 --asn 65001 \\
  --bgp-peering-address 10.1.255.1 --local-address-prefixes 10.1.255.1/32

az network vpn-connection create -g rg-hybrid -n cn-onprem \\
  --vnet-gateway1 vgw-hub --local-gateway2 lng-onprem \\
  --shared-key "<redacted>" --enable-bgp''')}
<h3>AWS (CLI)</h3>
{code('aws cli', '''
aws ec2 create-transit-gateway --options \\
  AmazonSideAsn=64512,VpnEcmpSupport=enable,DefaultRouteTablePropagation=enable

aws ec2 create-customer-gateway --type ipsec.1 \\
  --public-ip 203.0.113.10 --bgp-asn 65001

aws ec2 create-vpn-connection --type ipsec.1 \\
  --customer-gateway-id cgw-0abc --transit-gateway-id tgw-0def \\
  --options "TunnelOptions=[{{TunnelInsideCidr=169.254.10.0/30}},{{TunnelInsideCidr=169.254.11.0/30}}]"''').replace('{{', '{').replace('}}', '}')}
<h3>{t('FortiGate: BGP with filtering', 'FortiGate : BGP avec filtrage')}</h3>
{code('FortiOS 7.4 · FG-HQ', '''
config router prefix-list
    edit "PL-ONPREM-OUT"
        config rule
            edit 1
                set prefix 10.1.0.0 255.255.0.0
            next
        end
    next
    edit "PL-AZURE-IN"
        config rule
            edit 1
                set prefix 10.100.0.0 255.255.0.0
                set le 24
            next
        end
    next
    edit "PL-AWS-IN"
        config rule
            edit 1
                set prefix 10.200.0.0 255.255.0.0
                set le 24
            next
        end
    next
end
config router bgp
    set as 65001
    set router-id 10.1.255.1
    set ebgp-multipath enable
    config neighbor
        edit "10.100.255.30"
            set remote-as 65515
            set ebgp-enforce-multihop enable
            set update-source "lo-bgp"
            set prefix-list-in "PL-AZURE-IN"
            set prefix-list-out "PL-ONPREM-OUT"
        next
        edit "169.254.10.1"
            set remote-as 64512
            set prefix-list-in "PL-AWS-IN"
            set prefix-list-out "PL-ONPREM-OUT"
        next
        edit "169.254.11.1"
            set remote-as 64512
            set prefix-list-in "PL-AWS-IN"
            set prefix-list-out "PL-ONPREM-OUT"
        next
    end
    config network
        edit 1
            set prefix 10.1.0.0 255.255.0.0
        next
    end
end''')}
<p>{t('Azure’s BGP peer address sits inside the GatewaySubnet (here <code>10.100.255.30</code>), so the FortiGate reaches it through the tunnel with eBGP multihop from a loopback. On AWS, the peers are the <code>.1</code> addresses of each inside /30, and <code>ebgp-multipath</code> lets both tunnels carry traffic.',
      'L’adresse BGP d’Azure se trouve dans le GatewaySubnet (ici <code>10.100.255.30</code>) : le FortiGate la joint à travers le tunnel en eBGP multihop depuis une loopback. Côté AWS, les pairs sont les adresses <code>.1</code> de chaque /30 interne, et <code>ebgp-multipath</code> permet aux deux tunnels de porter du trafic.')}</p>"""),
        ("validation", t("Validation", "Validation"), f"""
<h2>{t('Validation test plan', 'Plan de tests de validation')}</h2>
{table([t('Test', 'Test'), t('How', 'Comment'), t('Expected result', 'Résultat attendu')],
       [[t('BGP sessions', 'Sessions BGP'), '<code>get router info bgp summary</code>', t('3 neighbors Established', '3 voisins en Established')],
        [t('Routes learned on-prem', 'Routes apprises sur site'), '<code>get router info routing-table bgp</code>', '10.100.0.0/16, 10.200.0.0/16'],
        [t('Routes learned by Azure', 'Routes apprises par Azure'), '<code>az network vnet-gateway list-learned-routes</code>', '10.1.0.0/16 ' + t('only', 'uniquement')],
        [t('Routes in AWS', 'Routes dans AWS'), t('TGW route table', 'Table de routage du TGW'), '10.1.0.0/16 ' + t('via VPN attachment (propagated)', 'via l’attache VPN (propagée)')],
        [t('No transit between clouds', 'Pas de transit entre clouds'), t('Azure VM → AWS VM ping', 'Ping VM Azure → VM AWS'), t('Fails, by design', 'Échoue, par conception')],
        [t('AWS tunnel redundancy', 'Redondance des tunnels AWS'), t('Shut tunnel 1', 'Couper le tunnel 1'), t('Traffic continues on tunnel 2', 'Le trafic continue sur le tunnel 2')],
        [t('End-to-end apps', 'Applications de bout en bout'), 'ICMP + TCP 443 ' + t('to each test VM', 'vers chaque VM de test'), t('Reachable, latency in PRTG', 'Joignable, latence dans PRTG')]])}"""),
        ("considerations", t("Pitfalls", "Points d’attention"), f"""
<h2>{t('Things to watch', 'Points d’attention')}</h2>
{bullets([t('Azure VPN Gateway creation can take <strong>30+ minutes</strong>: start it first.', 'La création d’une Azure VPN Gateway peut prendre <strong>plus de 30 minutes</strong> : la lancer en premier.'),
          t('AWS tunnel inside CIDRs must be /30s from 169.254.0.0/16, avoiding the ranges AWS reserves.', 'Les inside CIDR des tunnels AWS doivent être des /30 de 169.254.0.0/16, hors des plages réservées par AWS.'),
          t('Overlapping prefixes between sites and clouds break everything. Plan the addressing before the first tunnel.', 'Des préfixes qui se chevauchent entre sites et clouds cassent tout. Planifier l’adressage avant le premier tunnel.'),
          t('Without inbound prefix lists, a mistake in a cloud route table can reach your LAN.', 'Sans prefix-list en entrée, une erreur dans une table de routage cloud peut atteindre votre LAN.')])}"""),
    ]
    have = {sid: (sid, lbl, html) for sid, lbl, html in sections}
    for k, (lbl, html) in X.items():
        have[k] = (k, lbl, html)
    return [have[k] for k in ORDER if k in have]


# ═════════════════════════ LAN ═════════════════════════
def lan(x):
    t = x.t
    topo = topo_svg(
        [("C1", "CORE-SW-01", "Catalyst 9500", 220, 40, "rt"), ("C2", "CORE-SW-02", "Catalyst 9500", 460, 40, "rt"),
         ("DA", "DIST-A1/A2", "2 × 3850 · HSRP", 120, 140, "sw"), ("DB", "DIST-B1/B2", "2 × 3850 · HSRP", 340, 140, "sw"), ("DC", "DIST-C1/C2", "2 × 3850 · HSRP", 560, 140, "sw"),
         ("A1", "ACC-A1", "2960X", 70, 245, "sv"), ("A2", "ACC-A2", "2960X", 175, 245, "sv"),
         ("B1", "ACC-B1", "2960X", 290, 245, "sv"), ("B2", "ACC-B2", "2960X", 395, 245, "sv"),
         ("X1", "ACC-C1", "2960X", 510, 245, "sv"), ("X2", "ACC-C2", "2960X", 615, 245, "sv")],
        [("C1", "C2", "", "h")] + [(c, d, "", "h") for c in ("C1", "C2") for d in ("DA", "DB", "DC")] +
        [("DA", "A1", "", ""), ("DA", "A2", "", ""), ("DB", "B1", "", ""), ("DB", "B2", "", ""), ("DC", "X1", "", ""), ("DC", "X2", "", "")],
        w=680, h=280,
        caption=t("Three tiers: dual core, a distribution pair per building (OSPF + HSRP), access switches per floor dual-homed to both members of the pair.",
                  "Trois couches : cœur doublé, une paire de distribution par bâtiment (OSPF + HSRP), des commutateurs d’accès par étage raccordés aux deux membres de la paire."))
    # ───────────── extra engineering detail ─────────────
    X = {}
    X["scope"] = (t("Scope", "Périmètre"), f"""
<h2>{t('Scope &amp; constraints', 'Périmètre &amp; contraintes')}</h2>
{table([t('Item', 'Élément'), t('Detail', 'Détail')],
       [[t('Campus', 'Campus'), t('3 buildings (A, B, C), 2 floors each, 800+ hosts on one flat /16', '3 bâtiments (A, B, C), 2 étages chacun, plus de 800 hôtes sur un /16 à plat')],
        [t('Core', 'Cœur'), '2 × Catalyst 9500'],
        [t('Distribution', 'Distribution'), t('1 pair per building: 6 × Catalyst 3850', '1 paire par bâtiment : 6 × Catalyst 3850')],
        [t('Access', 'Accès'), t('6 × Catalyst 2960X (one per floor)', '6 × Catalyst 2960X (un par étage)')],
        [t('Endpoints', 'Terminaux'), t('Workstations, IP phones, industrial sensors and cameras, servers, guests', 'Postes, téléphones IP, capteurs et caméras industriels, serveurs, invités')]])}
<h3>{t('Constraints', 'Contraintes')}</h3>
{bullets([t('Some industrial devices have hard-coded IP settings: they had to be moved with DHCP reservations or a planned re-IP, not silently.', 'Certains équipements industriels ont une IP figée : il fallait les migrer via réservations DHCP ou une renumérotation planifiée, pas en silence.'),
          t('No long outage: changes floor by floor, outside production peaks.', 'Pas de longue coupure : changements étage par étage, hors pics de production.'),
          t('Reuse the switch models already in stock.', 'Réutiliser les modèles de commutateurs déjà en stock.')])}""")

    X["asis"] = (t("As-is audit", "Audit de l’existant"), f"""
<h2>{t('As-is audit: what was wrong', 'Audit de l’existant : ce qui n’allait pas')}</h2>
{table(['#', t('Finding', 'Constat'), t('Impact', 'Impact'), t('Severity', 'Sévérité')],
       [['F-01', t('One /16 for everyone: 800+ hosts in one broadcast domain', 'Un /16 pour tous : 800+ hôtes dans un seul domaine de diffusion'), t('Broadcast and ARP load on every host; any storm hits everything', 'Charge broadcast et ARP sur chaque hôte ; une tempête touche tout'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-02', t('No segmentation between users, IoT, guests and servers', 'Aucune segmentation entre utilisateurs, IoT, invités et serveurs'), t('A compromised camera can reach the file servers', 'Une caméra compromise peut atteindre les serveurs de fichiers'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-03', t('Single default gateway', 'Passerelle par défaut unique'), t('One device failure stops the whole campus', 'Une panne d’équipement arrête tout le campus'), '<span style="color:var(--red)">' + t('High', 'Haute') + '</span>'],
        ['F-04', t('STP root elected by chance (lowest MAC: an old access switch)', 'Racine STP élue au hasard (plus petite MAC : un vieux switch d’accès)'), t('Sub-optimal paths, slow and unpredictable convergence', 'Chemins sous-optimaux, convergence lente et imprévisible'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-05', t('Single 1 Gb/s uplinks, saturated at peak', 'Uplinks uniques à 1 Gb/s, saturés aux heures de pointe'), t('Slow file access, voice quality drops', 'Accès fichiers lents, qualité voix dégradée'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-06', t('No access-port protection (no BPDU guard, no DHCP snooping)', 'Aucune protection des ports d’accès (pas de BPDU guard ni DHCP snooping)'), t('A home router plugged in can hand out addresses or loop the network', 'Un routeur domestique branché peut distribuer des adresses ou boucler le réseau'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>'],
        ['F-07', t('SNMPv2c with a default community', 'SNMPv2c avec une communauté par défaut'), t('Device information readable by anyone on the LAN', 'Informations des équipements lisibles par n’importe qui sur le LAN'), '<span style="color:var(--amber)">' + t('Medium', 'Moyenne') + '</span>']])}""")

    X["requirements"] = (t("Requirements", "Exigences"), f"""
<h2>{t('Requirements', 'Exigences')}</h2>
{table(['ID', t('Requirement', 'Exigence'), t('Acceptance criterion', 'Critère d’acceptation')],
       [['REQ-01', t('Segment by role and by building', 'Segmenter par rôle et par bâtiment'), t('Each role in its own /24 per building', 'Chaque rôle dans son /24 par bâtiment')],
        ['REQ-02', t('Gateway redundancy', 'Redondance des passerelles'), t('Users keep their gateway if one distribution switch fails (&lt; 1 s)', 'Les utilisateurs gardent leur passerelle si un commutateur de distribution tombe (&lt; 1 s)')],
        ['REQ-03', t('No single uplink', 'Pas d’uplink unique'), t('Every access switch dual-homed with LACP', 'Chaque switch d’accès raccordé deux fois en LACP')],
        ['REQ-04', t('Predictable STP', 'STP prévisible'), t('Root and secondary root fixed per VLAN, aligned with HSRP active', 'Racine et racine secondaire fixées par VLAN, alignées sur HSRP actif')],
        ['REQ-05', t('Guests internet-only, IoT to its servers only', 'Invités internet seul, IoT vers ses serveurs seuls'), t('ACL tests in the policy matrix all pass', 'Tous les tests ACL de la matrice passent')],
        ['REQ-06', t('Access ports protected', 'Ports d’accès protégés'), t('BPDU guard, DHCP snooping, DAI, port-security, storm control', 'BPDU guard, DHCP snooping, DAI, port-security, storm control')],
        ['REQ-07', t('Secure monitoring', 'Supervision sécurisée'), t('SNMPv3 authPriv only, from the PRTG server only', 'SNMPv3 authPriv uniquement, depuis le serveur PRTG uniquement')]])}""")

    rows = []
    for b, net, g in [("A", "10.10", "192.168.30"), ("B", "10.20", "192.168.31"), ("C", "10.30", "192.168.32")]:
        rows.append([t('Building', 'Bâtiment') + ' ' + b, f'{net}.10.0/24', f'{net}.20.0/24', f'{g}.0/24', f'{net}.40.0/24', f'{net}.50.0/24'])
    X["addressing"] = (t("Addressing plan", "Plan d’adressage"), f"""
<h2>{t('Addressing plan', 'Plan d’adressage')}</h2>
{table([t('Building', 'Bâtiment'), 'VLAN 10 · Corporate', 'VLAN 20 · Voice', 'VLAN 30 · Guest', 'VLAN 40 · IoT', 'VLAN 50 · Mgmt'], rows)}
{table([t('Block', 'Bloc'), t('Use', 'Usage')],
       [['10.10.60.0/24', t('Servers (VLAN 60, building A server room only)', 'Serveurs (VLAN 60, salle serveurs du bâtiment A uniquement)')],
        ['10.255.0.0/24', t('Point-to-point /30 links distribution ↔ core', 'Liens point à point /30 distribution ↔ cœur')],
        ['10.255.255.0/24', t('Loopbacks /32 (OSPF router IDs)', 'Loopbacks /32 (router ID OSPF)')],
        [t('.1 / .2 / .3 in every user subnet', '.1 / .2 / .3 dans chaque sous-réseau utilisateur'), t('HSRP virtual IP / first member / second member', 'IP virtuelle HSRP / premier membre / second membre')]])}
{note(t('Each building summarises into one /16 towards the core (10.10/16, 10.20/16, 10.30/16): small routing tables and a clean failure domain per building.', 'Chaque bâtiment se résume en un /16 vers le cœur (10.10/16, 10.20/16, 10.30/16) : petites tables de routage et un domaine de panne propre par bâtiment.'))}""")

    X["design"] = (t("Design choices", "Choix de conception"), f"""
<h2>{t('Design choices', 'Choix de conception')}</h2>
{dcards([(t('routing at distribution', 'routage en distribution'), t('Layer 3 stops at each building', 'La couche 3 s’arrête à chaque bâtiment'), t('VLANs never cross buildings, so a loop or a broadcast storm stays inside one building.', 'Les VLAN ne traversent jamais les bâtiments : une boucle ou une tempête de broadcast reste dans un seul bâtiment.')),
          (t('why OSPF', 'pourquoi OSPF'), t('Open standard, fast and simple here', 'Standard ouvert, rapide et simple ici'), t('One area 0 is enough at this size; summaries per building keep it light. EIGRP would tie the design to Cisco.', 'Une seule zone 0 suffit à cette taille ; les résumés par bâtiment l’allègent. EIGRP lierait la conception à Cisco.')),
          (t('why HSRP', 'pourquoi HSRP'), t('Mature on this hardware', 'Mature sur ce matériel'), t('HSRPv2 with tracking and preemption. VRRP would work too; GLBP adds load balancing but complicates troubleshooting.', 'HSRPv2 avec suivi et préemption. VRRP conviendrait aussi ; GLBP ajoute du partage de charge mais complique le dépannage.')),
          (t('why align STP and HSRP', 'pourquoi aligner STP et HSRP'), t('One switch does both jobs per VLAN', 'Un seul switch fait les deux par VLAN'), t('If the STP root and the HSRP active gateway are on different switches, traffic crosses the inter-switch link for nothing.', 'Si la racine STP et la passerelle HSRP active sont sur deux switchs différents, le trafic traverse le lien inter-switch inutilement.'))])}""")

    X["stp"] = (t("STP & HSRP alignment", "Alignement STP & HSRP"), f"""
<h2>{t('Spanning tree and HSRP: load sharing per VLAN', 'Spanning tree et HSRP : partage de charge par VLAN')}</h2>
{table(['VLAN', t('STP root (primary)', 'Racine STP (primaire)'), t('STP root (secondary)', 'Racine STP (secondaire)'), t('HSRP active (priority 110)', 'HSRP actif (priorité 110)')],
       [['10 · Corporate', 'DIST-x1', 'DIST-x2', 'DIST-x1'], ['20 · Voice', 'DIST-x2', 'DIST-x1', 'DIST-x2'], ['30 · Guest', 'DIST-x2', 'DIST-x1', 'DIST-x2'],
        ['40 · IoT', 'DIST-x1', 'DIST-x2', 'DIST-x1'], ['50 · Mgmt', 'DIST-x1', 'DIST-x2', 'DIST-x1']])}
{code('Cisco IOS-XE · DIST-A1', '''
spanning-tree mode rapid-pvst
spanning-tree vlan 10,40,50 root primary
spanning-tree vlan 20,30 root secondary
!
interface Port-channel1
 description to DIST-A2 (inter-switch, all user VLANs)
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,40,50''')}
<p>{t('Both members of the pair forward traffic: one carries corporate, IoT and management, the other voice and guests. Each takes everything if its partner fails.', 'Les deux membres de la paire transmettent : l’un porte métier, IoT et administration, l’autre voix et invités. Chacun reprend tout si son partenaire tombe.')}</p>""")

    X["uplinks"] = (t("Uplinks & LACP", "Uplinks & LACP"), f"""
<h2>{t('Uplinks and port-channels', 'Uplinks et port-channels')}</h2>
{table([t('Link', 'Lien'), t('Type', 'Type'), t('Bandwidth', 'Débit'), t('Notes', 'Remarques')],
       [[t('Access → distribution', 'Accès → distribution'), t('L2 trunk, one link to each member of the pair', 'Trunk L2, un lien vers chaque membre de la paire'), '2 × 1 Gb/s', t('One forwarding per VLAN thanks to the STP split', 'Un actif par VLAN grâce au partage STP')],
        [t('Distribution pair interconnect', 'Interconnexion de la paire'), t('L2 trunk, LACP port-channel', 'Trunk L2, port-channel LACP'), '2 × 10 Gb/s', t('Carries HSRP hellos and failover traffic', 'Porte les hellos HSRP et le trafic de secours')],
        [t('Distribution → core', 'Distribution → cœur'), t('L3 routed /30, OSPF point-to-point', 'L3 routé /30, OSPF point à point'), '2 × 10 Gb/s ' + t('per switch', 'par switch'), t('ECMP across both core switches', 'ECMP sur les deux switchs de cœur')],
        [t('Core ↔ core', 'Cœur ↔ cœur'), t('L3 LACP port-channel', 'Port-channel LACP L3'), '2 × 40 Gb/s', t('Server farm and internet edge', 'Salle serveurs et sortie internet')]])}
{note(t('Distribution-to-core links are routed, not trunks: no spanning tree across the core, and OSPF reroutes in well under a second.', 'Les liens distribution-cœur sont routés, pas en trunk : pas de spanning tree dans le cœur, et OSPF recalcule en bien moins d’une seconde.'))}""")

    X["policy"] = (t("Inter-VLAN policy", "Politique inter-VLAN"), f"""
<h2>{t('Inter-VLAN policy matrix', 'Matrice de politique inter-VLAN')}</h2>
{table([t('From \\ To', 'De \\ Vers'), 'Corporate', 'Voice', 'Guest', 'IoT', 'Mgmt', 'Servers', 'Internet'],
       [['Corporate', '✓', 'SIP', '✗', '✗', '✗', '✓', '✓'],
        ['Voice', 'SIP', '✓', '✗', '✗', '✗', t('call manager', 'serveur d’appels'), '✗'],
        ['Guest', '✗', '✗', '✗ ' + t('(client isolation)', '(isolement client)'), '✗', '✗', '✗', '✓'],
        ['IoT', '✗', '✗', '✗', '✓', '✗', t('its servers only', 'ses serveurs seulement'), '✗'],
        ['Mgmt', '✓', '✓', '✓', '✓', '✓', '✓', t('updates only', 'mises à jour seulement')],
        ['Servers', t('replies', 'réponses'), t('replies', 'réponses'), '✗', t('replies', 'réponses'), '✗', '✓', t('updates only', 'mises à jour seulement')]])}
<p>{t('Policies are enforced with inbound ACLs on each SVI at distribution, written from the source VLAN’s point of view, so each ACL stays short.', 'Les politiques sont appliquées par des ACL en entrée sur chaque SVI en distribution, écrites du point de vue du VLAN source : chaque ACL reste courte.')}</p>""")

    X["qos"] = (t("Voice & QoS", "Voix & QoS"), f"""
<h2>{t('Voice quality and QoS', 'Qualité de la voix et QoS')}</h2>
{bullets([t('<strong>Trust boundary at the phone:</strong> the access port trusts DSCP only when a Cisco IP phone is detected (CDP), so a PC cannot mark itself as voice.', '<strong>Frontière de confiance au téléphone :</strong> le port d’accès ne fait confiance au DSCP que si un téléphone IP Cisco est détecté (CDP) ; un PC ne peut pas se marquer en voix.'),
          t('<strong>Voice VLAN 20</strong> on the same port as the PC (<code>switchport voice vlan 20</code>).', '<strong>VLAN voix 20</strong> sur le même port que le PC (<code>switchport voice vlan 20</code>).'),
          t('<strong>Priority queue for EF</strong> on every uplink; signalling (CS3) in its own queue.', '<strong>File prioritaire pour EF</strong> sur chaque uplink ; la signalisation (CS3) dans sa propre file.')])}
{code('Cisco IOS · ACC-A1', '''
mls qos
interface range GigabitEthernet0/1 - 46
 mls qos trust device cisco-phone
 mls qos trust dscp
 priority-queue out''')}""")

    X["hardening"] = (t("Security hardening", "Durcissement sécurité"), f"""
<h2>{t('Security hardening', 'Durcissement sécurité')}</h2>
{table([t('Control', 'Contrôle'), t('Where', 'Où'), t('What it stops', 'Ce qu’il empêche')],
       [['BPDU guard + PortFast', t('All access ports', 'Tous les ports d’accès'), t('A switch plugged in by a user creating a loop', 'Un switch branché par un utilisateur créant une boucle')],
        ['DHCP snooping', t('VLANs 10–40, uplinks trusted', 'VLAN 10–40, uplinks de confiance'), t('Rogue DHCP servers (home routers)', 'Serveurs DHCP illégitimes (box personnelles)')],
        [t('Dynamic ARP inspection', 'Inspection ARP dynamique'), t('VLANs 10–40', 'VLAN 10–40'), t('ARP spoofing / man-in-the-middle', 'Usurpation ARP / attaque de l’homme du milieu')],
        ['Port-security (max 3)', t('Access ports', 'Ports d’accès'), t('Unmanaged switches and MAC flooding', 'Switchs non gérés et saturation de la table MAC')],
        ['Storm control (1 %)', t('Access ports, broadcast + multicast', 'Ports d’accès, broadcast + multicast'), t('A single faulty NIC flooding the VLAN', 'Une carte réseau défaillante qui inonde le VLAN')],
        [t('Native VLAN 99, unused ports shut in VLAN 99', 'VLAN natif 99, ports inutilisés éteints en VLAN 99'), t('Trunks and spare ports', 'Trunks et ports libres'), t('VLAN hopping, unauthorised connections', 'Saut de VLAN, connexions non autorisées')],
        [t('SSHv2 only, VTY ACL', 'SSHv2 uniquement, ACL VTY'), t('All switches', 'Tous les switchs'), t('Management from outside VLAN 50', 'Administration depuis hors du VLAN 50')]])}
{code('Cisco IOS-XE · all switches · SNMPv3 authPriv', '''
ip access-list standard ACL-NMS
 permit 10.10.60.20
snmp-server group NMS v3 priv access ACL-NMS
snmp-server user prtg NMS v3 auth sha ******** priv aes 128 ********
no snmp-server community public
!
line vty 0 15
 transport input ssh
 access-class ACL-MGMT in''')}""")

    X["migration"] = (t("Migration plan", "Plan de migration"), f"""
<h2>{t('Migration plan', 'Plan de migration')}</h2>
{steps([(t('Build in parallel', 'Construire en parallèle'), t('New distribution pairs and core installed next to the old flat network, routed to it through one temporary link.', 'Nouvelles paires de distribution et cœur installés à côté de l’ancien réseau à plat, reliés par un lien routé temporaire.')),
        (t('Prepare DHCP', 'Préparer le DHCP'), t('New scopes per VLAN; reservations for IoT devices that cannot change IP easily; short lease time on the old scope one week before.', 'Nouvelles étendues par VLAN ; réservations pour les IoT difficiles à renuméroter ; bail court sur l’ancienne étendue une semaine avant.')),
        (t('Move one floor at a time', 'Migrer un étage à la fois'), t('Re-patch the floor’s access switch to the new distribution pair, then renew leases. About 30 minutes per floor.', 'Recâbler le switch d’accès de l’étage vers la nouvelle paire, puis renouveler les baux. Environ 30 minutes par étage.')),
        (t('Servers last', 'Serveurs en dernier'), t('Servers keep their IPs: VLAN 60 is created with the old gateway address so nothing on them changes.', 'Les serveurs gardent leur IP : le VLAN 60 reprend l’ancienne adresse de passerelle pour que rien ne change sur eux.')),
        (t('Decommission', 'Décommissionnement'), t('Remove the temporary link and the old /16 once the ping matrix and user checks are green everywhere.', 'Suppression du lien temporaire et de l’ancien /16 une fois la matrice de ping et les contrôles utilisateurs au vert partout.'))])}
<p>{t('<strong>Rollback per floor:</strong> re-patch the access switch to the old network; the old DHCP scope stays active until the end.', '<strong>Retour arrière par étage :</strong> recâbler le switch d’accès vers l’ancien réseau ; l’ancienne étendue DHCP reste active jusqu’à la fin.')}</p>""")

    X["tests"] = (t("Test plan", "Plan de tests"), f"""
<h2>{t('Test plan (EVE-NG)', 'Plan de tests (EVE-NG)')}</h2>
{table(['ID', t('Test', 'Test'), t('Method', 'Méthode'), t('Expected', 'Attendu')],
       [['TC-01', t('Gateway failover', 'Bascule de passerelle'), t('Continuous ping from VLAN 10, reload DIST-A1', 'Ping continu depuis le VLAN 10, reload de DIST-A1'), t('&lt; 1 s loss; DIST-A2 active', '&lt; 1 s de perte ; DIST-A2 actif')],
        ['TC-02', t('Uplink tracking', 'Suivi d’uplink'), t('Shut DIST-A1’s core uplinks', 'Shutdown des uplinks cœur de DIST-A1'), t('Priority drops 20, DIST-A2 takes over', 'Priorité −20, DIST-A2 prend le relais')],
        ['TC-03', t('STP root placement', 'Placement de la racine STP'), '<code>show spanning-tree root</code>', t('Matches the alignment table', 'Conforme à la table d’alignement')],
        ['TC-04', t('Access uplink failure', 'Panne d’uplink d’accès'), t('Unplug one access uplink', 'Débrancher un uplink d’accès'), t('RSTP converges, no user impact', 'RSTP converge, aucun impact utilisateur')],
        ['TC-05', t('Core switch failure', 'Panne d’un switch de cœur'), t('Reload CORE-SW-01', 'Reload de CORE-SW-01'), t('OSPF ECMP via CORE-SW-02', 'ECMP OSPF via CORE-SW-02')],
        ['TC-06', t('Guest isolation', 'Isolement invités'), t('Guest → 10.10.10.0/24 and → internet', 'Invité → 10.10.10.0/24 et → internet'), t('Denied / allowed', 'Refusé / autorisé')],
        ['TC-07', t('Rogue DHCP', 'DHCP illégitime'), t('DHCP server on an access port', 'Serveur DHCP sur un port d’accès'), t('Offers dropped', 'Offres rejetées')],
        ['TC-08', t('ARP spoofing', 'Usurpation ARP'), t('Gratuitous ARP for the gateway IP', 'ARP gratuit pour l’IP de la passerelle'), t('Dropped by DAI, logged', 'Rejeté par DAI, journalisé')],
        ['TC-09', t('Loop on an access port', 'Boucle sur un port d’accès'), t('Connect a small switch', 'Brancher un petit switch'), t('Port err-disabled by BPDU guard', 'Port err-disabled par BPDU guard')],
        ['TC-10', t('Broadcast storm', 'Tempête de broadcast'), t('Flood broadcasts from one host', 'Inondation de broadcast depuis un hôte'), t('Storm control limits it to that port', 'Le storm control la limite à ce port')]])}""")

    X["outputs"] = (t("Verification outputs", "Sorties de vérification"), f"""
<h2>{t('What the verification looks like', 'À quoi ressemble la vérification')}</h2>
{code('DIST-A1 · HSRP', '''
DIST-A1# show standby brief
                     P indicates configured to preempt.
Interface   Grp  Pri P State   Active          Standby         Virtual IP
Vl10        10   110 P Active  local           10.10.10.3      10.10.10.1
Vl20        20   90  P Standby 10.10.20.3      local           10.10.20.1
Vl30        30   90  P Standby 192.168.30.3    local           192.168.30.1
Vl40        40   110 P Active  local           10.10.40.3      10.10.40.1
Vl50        50   110 P Active  local           10.10.50.3      10.10.50.1''')}
{code('DIST-A1 · spanning tree roots', '''
DIST-A1# show spanning-tree root
Vlan        Root ID            Cost  Time  Age  Root Port
VLAN0010    24586 aabb.cc00.a100    0     2   20  -
VLAN0020    24596 aabb.cc00.a200    4     2   20  Po1
VLAN0030    24606 aabb.cc00.a200    4     2   20  Po1
VLAN0040    24616 aabb.cc00.a100    0     2   20  -
VLAN0050    24626 aabb.cc00.a100    0     2   20  -''')}
{code('DIST-A1 · OSPF and port-channels', '''
DIST-A1# show ip ospf neighbor
Neighbor ID     Pri   State      Dead Time   Address         Interface
10.255.255.1      0   FULL/  -   00:00:33    10.255.0.1      Te1/1/1
10.255.255.2      0   FULL/  -   00:00:35    10.255.0.5      Te1/1/2

DIST-A1# show etherchannel summary | i Po
1      Po1(SU)         LACP        Te1/1/3(P)  Te1/1/4(P)''')}""")

    X["failures"] = (t("Failure scenarios", "Scénarios de panne"), f"""
<h2>{t('Failure scenarios', 'Scénarios de panne')}</h2>
{table([t('Failure', 'Panne'), t('What reacts', 'Ce qui réagit'), t('User impact (lab)', 'Impact utilisateur (lab)')],
       [[t('One distribution switch down', 'Un switch de distribution tombe'), t('HSRP + RSTP move to its partner', 'HSRP + RSTP basculent sur le partenaire'), t('&lt; 1 s', '&lt; 1 s')],
        [t('Distribution uplinks to core down', 'Uplinks distribution → cœur tombés'), t('Tracking lowers HSRP priority; partner becomes active', 'Le suivi baisse la priorité HSRP ; le partenaire devient actif'), t('&lt; 1 s', '&lt; 1 s')],
        [t('One core switch down', 'Un switch de cœur tombe'), t('OSPF uses the remaining ECMP path', 'OSPF utilise le chemin ECMP restant'), t('Sub-second', 'Moins d’une seconde')],
        [t('Access switch down', 'Un switch d’accès tombe'), t('Only that floor is affected', 'Seul cet étage est touché'), t('Floor offline: spare switch + config backup', 'Étage hors ligne : switch de secours + sauvegarde de config')],
        [t('Loop created by a user', 'Boucle créée par un utilisateur'), t('BPDU guard shuts the port', 'BPDU guard coupe le port'), t('None outside that port', 'Aucun hors de ce port')]])}""")

    X["troubleshooting"] = (t("Troubleshooting", "Dépannage"), f"""
<h2>{t('Troubleshooting guide', 'Guide de dépannage')}</h2>
{table([t('Symptom', 'Symptôme'), t('First check', 'Première vérification'), t('Likely cause → fix', 'Cause probable → correction')],
       [[t('Users get no IP address', 'Les utilisateurs n’obtiennent pas d’IP'), '<code>show ip dhcp snooping statistics</code>', t('Uplink not trusted for snooping → <code>ip dhcp snooping trust</code> on the uplink', 'Uplink non approuvé pour le snooping → <code>ip dhcp snooping trust</code> sur l’uplink')],
        [t('Port keeps going down', 'Un port tombe sans cesse'), '<code>show interfaces status err-disabled</code>', t('BPDU guard or port-security violation → remove the device, then shut / no shut', 'Violation BPDU guard ou port-security → retirer l’équipement, puis shut / no shut')],
        [t('Both HSRP members active', 'Les deux membres HSRP actifs'), '<code>show standby</code>', t('Inter-switch link down or VLAN not allowed on it → fix the trunk', 'Lien inter-switch coupé ou VLAN non autorisé dessus → corriger le trunk')],
        [t('Slow traffic in one VLAN', 'Trafic lent dans un VLAN'), '<code>show spanning-tree vlan X</code>', t('Root not where planned → reapply root primary / secondary', 'Racine pas à l’endroit prévu → réappliquer root primary / secondary')],
        [t('Phone works, no call quality', 'Le téléphone marche, appels de mauvaise qualité'), '<code>show mls qos interface</code>', t('Trust state not cisco-phone → reapply the QoS template', 'État de confiance différent de cisco-phone → réappliquer le modèle QoS')]])}""")

    X["lessons"] = (t("Design rules", "Règles de conception"), f"""
<h2>{t('Design rules worth keeping', 'Règles de conception à retenir')}</h2>
{bullets([t('Gateway redundancy needs <strong>two</strong> gateways: plan distribution as pairs from the start.', 'La redondance de passerelle demande <strong>deux</strong> passerelles : prévoir la distribution en paires dès le départ.'),
          t('Never let STP pick its own root: fix primary and secondary per VLAN.', 'Ne jamais laisser STP choisir sa racine : fixer primaire et secondaire par VLAN.'),
          t('Route between buildings, switch inside them: failures stay local.', 'Router entre bâtiments, commuter à l’intérieur : les pannes restent locales.'),
          t('Plan IoT migrations device by device; they are the ones that break.', 'Planifier la migration IoT équipement par équipement ; ce sont eux qui cassent.')])}""")

    ORDER = ["overview", "scope", "asis", "requirements", "architecture", "addressing", "design", "stp", "uplinks", "policy", "qos", "hardening",
             "implementation", "config", "migration", "tests", "outputs", "results", "failures", "operations", "troubleshooting", "lessons"]
    sections = [
        ("overview", t("Context", "Contexte"), f"""
<h2>{t('Context &amp; objectives', 'Contexte &amp; objectifs')}</h2>
{note(t('Design and lab validation in EVE-NG. The topology and configurations describe the architecture; figures are not presented as independently audited production results.',
        'Conception et validation en lab sous EVE-NG. La topologie et les configurations décrivent l’architecture ; les chiffres ne sont pas présentés comme des résultats de production audités.'))}
<p>{t('The starting point was a <strong>flat network</strong>: one /16 subnet with more than 800 hosts in a single broadcast domain, no segmentation, and uplinks that saturated. Any broadcast storm or compromised device could reach everything.',
      'Le point de départ : un <strong>réseau à plat</strong>, un seul /16 avec plus de 800 hôtes dans un même domaine de diffusion, aucune segmentation et des liaisons montantes saturées. Une tempête de broadcast ou un poste compromis pouvait tout atteindre.')}</p>
{bullets([t('Structure the campus into core, distribution and access tiers.', 'Structurer le campus en couches cœur, distribution et accès.'),
          t('Segment by role with VLANs and filter between segments with ACLs.', 'Segmenter par usage avec des VLAN et filtrer entre segments avec des ACL.'),
          t('Remove single points of failure for user gateways (HSRP).', 'Supprimer les points uniques de défaillance des passerelles (HSRP).'),
          t('Make the network observable with SNMPv3 and PRTG.', 'Rendre le réseau observable avec SNMPv3 et PRTG.')])}"""),
        ("architecture", "Architecture", f"""
<h2>Architecture</h2>
{topo}
<h3>{t('VLAN roles (building A shown; B and C use 10.20.x and 10.30.x)', 'Rôles des VLAN (bâtiment A ; B et C utilisent 10.20.x et 10.30.x)')}</h3>
{table(['VLAN', t('Name', 'Nom'), t('Subnet', 'Sous-réseau'), t('Purpose', 'Usage')],
       [['10', 'Corporate', '10.10.10.0/24', t('User workstations', 'Postes utilisateurs')],
        ['20', 'Voice', '10.10.20.0/24', t('IP phones (QoS marked)', 'Téléphones IP (marquage QoS)')],
        ['30', 'Guest', '192.168.30.0/24', t('Internet only, isolated', 'Internet uniquement, isolé')],
        ['40', 'IoT', '10.10.40.0/24', t('Industrial sensors &amp; cameras', 'Capteurs industriels &amp; caméras')],
        ['50', 'Management', '10.10.50.0/24', t('Network device management', 'Administration des équipements')],
        ['60', 'Servers', '10.10.60.0/24', t('Application &amp; file servers', 'Serveurs applicatifs &amp; fichiers')],
        ['99', 'Native / blackhole', '—', t('Unused ports, trunk native VLAN', 'Ports inutilisés, VLAN natif des trunks')]])}"""),
        ("implementation", t("Implementation", "Mise en œuvre"), f"""
<h2>{t('Implementation', 'Mise en œuvre')}</h2>
{steps([(t('Audit &amp; traffic baseline', 'Audit &amp; mesure du trafic'), t('Mapped the flat topology with CDP/LLDP, measured broadcast levels and uplink utilisation.', 'Cartographie de la topologie à plat via CDP/LLDP, mesure du broadcast et de l’utilisation des liaisons montantes.')),
        (t('3-tier design', 'Conception 3 couches'), t('Dual Catalyst 9500 core, a pair of distribution switches per building, access per floor with LACP uplinks to both members of the pair.', 'Cœur Catalyst 9500 doublé, une paire de commutateurs de distribution par bâtiment, accès par étage avec uplinks LACP vers les deux membres.')),
        (t('VLANs &amp; trunks', 'VLAN &amp; trunks'), t('802.1Q trunks with explicit allowed-VLAN lists and an unused native VLAN (99). Unused VLANs pruned.', 'Trunks 802.1Q avec listes de VLAN autorisés explicites et VLAN natif inutilisé (99). VLAN inutiles élagués.')),
        (t('OSPF &amp; HSRP', 'OSPF &amp; HSRP'), t('SVIs on distribution switches, OSPF area 0 towards the core, HSRPv2 per VLAN with interface tracking and sub-second timers.', 'SVI sur la distribution, OSPF zone 0 vers le cœur, HSRPv2 par VLAN avec suivi d’interface et timers sous la seconde.')),
        (t('ACL enforcement', 'Application des ACL'), t('Guest blocked from internal VLANs, IoT allowed only to its servers, management reachable only from the network team.', 'Invités bloqués vers les VLAN internes, IoT limité à ses serveurs, administration réservée à l’équipe réseau.')),
        (t('Monitoring &amp; validation', 'Supervision &amp; validation'), t('SNMPv3 to PRTG (utilisation, CPU/memory, STP changes). Validated with a ping matrix across VLANs, captures and STP root checks.', 'SNMPv3 vers PRTG (utilisation, CPU/mémoire, changements STP). Validation par matrice de ping inter-VLAN, captures et contrôle de la racine STP.'))])}"""),
        ("config", "Configuration", f"""
<h2>{t('Key configuration', 'Configuration clé')}</h2>
<h3>{t('SVI with HSRP (sub-second timers + tracking)', 'SVI avec HSRP (timers sous la seconde + suivi)')}</h3>
{code('Cisco IOS-XE · DIST-A1', '''
interface Vlan10
 description Corporate
 ip address 10.10.10.2 255.255.255.0
 ip helper-address 10.10.60.10
 ! DIST-A2 uses .3, priority 100
 standby version 2
 standby 10 ip 10.10.10.1
 standby 10 timers msec 250 msec 750
 standby 10 priority 110
 standby 10 preempt
 standby 10 track 1 decrement 20
!
track 1 interface GigabitEthernet1/0/49 line-protocol''')}
<h3>OSPF</h3>
{code('Cisco IOS-XE · DIST-A', '''
router ospf 1
 router-id 10.10.50.2
 passive-interface default
 no passive-interface GigabitEthernet1/0/49
 network 10.10.10.0 0.0.0.255 area 0
 network 10.10.20.0 0.0.0.255 area 0
 network 10.10.40.0 0.0.0.255 area 0
 network 10.10.50.0 0.0.0.255 area 0
 network 10.10.60.0 0.0.0.255 area 0''')}
<h3>{t('Guest isolation ACL', 'ACL d’isolement invités')}</h3>
{code('Cisco IOS-XE · DIST-A', '''
ip access-list extended GUEST-IN
 remark Guest: internet only
 deny   ip 192.168.30.0 0.0.0.255 10.0.0.0 0.255.255.255
 deny   ip 192.168.30.0 0.0.0.255 172.16.0.0 0.15.255.255
 permit udp 192.168.30.0 0.0.0.255 any eq 53
 permit ip 192.168.30.0 0.0.0.255 any
!
interface Vlan30
 ip access-group GUEST-IN in''')}
<h3>{t('Access port hardening', 'Durcissement des ports d’accès')}</h3>
{code('Cisco IOS · ACC-A1', '''
interface range GigabitEthernet0/1 - 46
 switchport mode access
 switchport access vlan 10
 switchport voice vlan 20
 switchport port-security maximum 3
 switchport port-security violation restrict
 spanning-tree portfast
 spanning-tree bpduguard enable
!
ip dhcp snooping
ip dhcp snooping vlan 10,20,30,40
ip arp inspection vlan 10,20,30,40''')}"""),
        ("results", t("Results", "Résultats"), f"""
<h2>{t('Results', 'Résultats')}</h2>
{dcards([('', t('Smaller blast radius', 'Rayon d’impact réduit'), t('From one /16 broadcast domain with 800+ hosts to /24 segments per role.', 'D’un domaine de diffusion /16 de plus de 800 hôtes à des segments /24 par usage.')),
          ('', t('Isolation', 'Isolement'), t('Guest and IoT traffic filtered at distribution; no direct path to corporate or server VLANs.', 'Trafic invités et IoT filtré en distribution : aucun chemin direct vers les VLAN métier ou serveurs.')),
          ('', t('Gateway redundancy', 'Redondance des passerelles'), t('HSRP switchover under one second in the lab with 250 / 750 ms timers, checked with continuous ping.', 'Bascule HSRP en moins d’une seconde en lab avec des timers 250 / 750 ms, vérifiée par ping continu.')),
          ('', t('Observability', 'Observabilité'), t('SNMPv3 on every switch, PRTG dashboards and STP topology-change alerts.', 'SNMPv3 sur chaque commutateur, tableaux de bord PRTG et alertes sur changement de topologie STP.'))])}"""),
        ("operations", t("Operations", "Exploitation"), f"""
<h2>{t('Verification commands', 'Commandes de vérification')}</h2>
{table([t('Command', 'Commande'), t('Checks', 'Vérifie')],
       [['<code>show standby brief</code>', t('HSRP active/standby per VLAN', 'HSRP actif/secours par VLAN')],
        ['<code>show ip ospf neighbor</code>', t('Adjacencies to the core', 'Adjacences vers le cœur')],
        ['<code>show spanning-tree root</code>', t('Root bridge placement per VLAN', 'Placement du pont racine par VLAN')],
        ['<code>show interfaces trunk</code>', t('Allowed and pruned VLANs', 'VLAN autorisés et élagués')],
        ['<code>show ip access-lists GUEST-IN</code>', t('ACL hit counters', 'Compteurs de l’ACL')]])}"""),
    ]
    have = {sid: (sid, lbl, html) for sid, lbl, html in sections}
    for k, (lbl, html) in X.items():
        have[k] = (k, lbl, html)
    return [have[k] for k in ORDER if k in have]


# ═════════════════════════ MONITORING ═════════════════════════
def monitoring(x):
    t = x.t
    topo = topo_svg(
        [("SW", t("Switches / routers", "Commutateurs / routeurs"), "SNMPv3", 90, 60, "sw"),
         ("FW", "FortiGate", "SNMPv3 + traps", 90, 150, "fw"),
         ("SV", t("Servers", "Serveurs"), "Zabbix agent", 90, 240, "sv"),
         ("ZB", "Zabbix server", t("triggers · actions", "déclencheurs · actions"), 330, 150, "rt"),
         ("PR", "PRTG", t("WAN / cloud sensors", "capteurs WAN / cloud"), 330, 260, "rt"),
         ("GL", "GLPI", t("tickets · SLA", "tickets · SLA"), 560, 90, "cl"),
         ("DB", t("NOC dashboards", "Tableaux NOC"), "Zabbix · PRTG maps", 560, 210, "cl")],
        [("SW", "ZB", "", ""), ("FW", "ZB", "", ""), ("SV", "ZB", "", ""), ("FW", "PR", "", ""),
         ("ZB", "GL", "webhook → API", "h"), ("ZB", "DB", "", "t"), ("PR", "DB", "", "t")],
        w=680, h=300,
        caption=t("Collection → detection → ticket: every high-severity problem opens (and later closes) a GLPI incident.",
                  "Collecte → détection → ticket : chaque problème de sévérité haute ouvre (puis referme) un incident GLPI."))
    # ───────────── extra engineering detail ─────────────
    X = {}
    X["scope"] = (t("Scope", "Périmètre"), f"""
<h2>{t('Scope &amp; my role', 'Périmètre &amp; mon rôle')}</h2>
{table([t('Item', 'Élément'), t('Detail', 'Détail')],
       [[t('Environment', 'Environnement'), t('Multisite industrial network: HQ + branches, FortiGate firewalls, Cisco and Huawei switching, Windows and Linux servers', 'Réseau industriel multisite : siège + agences, pare-feu FortiGate, commutation Cisco et Huawei, serveurs Windows et Linux')],
        [t('Tools', 'Outils'), t('Zabbix (collection, triggers), PRTG (WAN and cloud sensors), GLPI (tickets), FortiAnalyzer (logs)', 'Zabbix (collecte, déclencheurs), PRTG (capteurs WAN et cloud), GLPI (tickets), FortiAnalyzer (logs)')],
        [t('My role', 'Mon rôle'), t('NOC engineer, then team leader at Condor Electronics: handled alerts and tickets daily, then redesigned how alerts become incidents', 'Ingénieur NOC, puis chef d’équipe chez Condor Electronics : traitement quotidien des alertes et tickets, puis refonte du passage de l’alerte à l’incident')],
        [t('Team', 'Équipe'), t('4 technicians + 2 engineers sharing the queue', '4 techniciens + 2 ingénieurs se partageant la file')]])}""")

    X["asis"] = (t("Before", "Avant"), f"""
<h2>{t('What was wrong before', 'Ce qui n’allait pas avant')}</h2>
{table(['#', t('Problem', 'Problème'), t('Consequence', 'Conséquence')],
       [['P-01', t('Alerts sent by email to a shared mailbox', 'Alertes envoyées par e-mail dans une boîte partagée'), t('Nobody knew who was handling what', 'Personne ne savait qui traitait quoi')],
        ['P-02', t('A site outage generated one alert per device behind it', 'Une panne de site générait une alerte par équipement derrière'), t('Dozens of emails, the real cause buried', 'Des dizaines d’e-mails, la vraie cause noyée')],
        ['P-03', t('Default template thresholds, no hysteresis', 'Seuils des modèles par défaut, sans hystérésis'), t('Flapping alerts, people learned to ignore them', 'Alertes oscillantes, les équipes ont appris à les ignorer')],
        ['P-04', t('No link between an alert and a ticket', 'Aucun lien entre une alerte et un ticket'), t('No history, no way to measure response time', 'Pas d’historique, impossible de mesurer le temps de réponse')],
        ['P-05', t('SNMPv2c with community strings', 'SNMPv2c avec des communautés'), t('Clear-text polling, readable by anyone on the path', 'Collecte en clair, lisible par quiconque sur le chemin')],
        ['P-06', t('Planned work raised alerts', 'Les interventions planifiées déclenchaient des alertes'), t('False incidents during every maintenance', 'Faux incidents à chaque maintenance')]])}""")

    X["requirements"] = (t("Requirements", "Exigences"), f"""
<h2>{t('Requirements', 'Exigences')}</h2>
{table(['ID', t('Requirement', 'Exigence'), t('How it is met', 'Comment elle est satisfaite')],
       [['REQ-01', t('Every actionable alert has an owner', 'Chaque alerte actionnable a un responsable'), t('Automatic GLPI ticket, assigned to the network group', 'Ticket GLPI automatique, affecté au groupe réseau')],
        ['REQ-02', t('One root cause, one ticket', 'Une cause, un ticket'), t('Trigger dependencies along the topology', 'Dépendances de déclencheurs le long de la topologie')],
        ['REQ-03', t('No flapping', 'Pas d’oscillation'), t('Recovery expressions below problem thresholds', 'Expressions de retour sous les seuils de déclenchement')],
        ['REQ-04', t('Tickets close themselves when the problem clears', 'Les tickets se ferment seuls quand le problème disparaît'), t('Recovery operation adds a follow-up and solves the ticket', 'L’opération de retour ajoute un suivi et résout le ticket')],
        ['REQ-05', t('Encrypted, restricted polling', 'Collecte chiffrée et restreinte'), t('SNMPv3 authPriv, ACL to the monitoring servers only', 'SNMPv3 authPriv, ACL vers les seuls serveurs de supervision')],
        ['REQ-06', t('Planned work stays silent', 'Les interventions planifiées restent silencieuses'), t('Zabbix maintenance periods linked to the change', 'Périodes de maintenance Zabbix liées au changement')],
        ['REQ-07', t('The monitoring watches itself', 'La supervision se surveille elle-même'), t('Cross-checks between Zabbix and PRTG + daily heartbeat', 'Contrôles croisés Zabbix / PRTG + heartbeat quotidien')]])}""")

    X["design"] = (t("Design choices", "Choix de conception"), f"""
<h2>{t('Design choices', 'Choix de conception')}</h2>
{dcards([(t('two tools, two jobs', 'deux outils, deux rôles'), t('Zabbix for depth, PRTG for the WAN', 'Zabbix pour la profondeur, PRTG pour le WAN'), t('Zabbix templates cover every device family; PRTG was already licensed and quick for ISP, tunnel and cloud endpoint checks. Each alert has exactly one source.', 'Les modèles Zabbix couvrent chaque famille d’équipements ; PRTG était déjà sous licence et rapide pour les liens FAI, tunnels et points cloud. Chaque alerte a une seule source.')),
          (t('webhook, not email', 'webhook plutôt qu’e-mail'), t('Structured tickets', 'Des tickets structurés'), t('The GLPI REST API receives host, severity, values and a graph link in fields, not free text, so tickets can be filtered and measured.', 'L’API REST de GLPI reçoit hôte, sévérité, valeurs et lien de graphe dans des champs, pas en texte libre : les tickets se filtrent et se mesurent.')),
          (t('tags everywhere', 'des tags partout'), t('Site, role, criticality', 'Site, rôle, criticité'), t('Every host carries tags. Actions, dashboards and maintenance windows select by tag instead of hand-made host lists.', 'Chaque hôte porte des tags. Actions, tableaux de bord et maintenances sélectionnent par tag au lieu de listes manuelles.')),
          (t('dependencies', 'dépendances'), t('Alert on the cause only', 'Alerter seulement sur la cause'), t('A site FortiGate down suppresses everything behind it: one ticket instead of thirty.', 'Un FortiGate de site tombé supprime tout ce qui est derrière : un ticket au lieu de trente.'))])}""")

    X["datamodel"] = (t("Data model", "Modèle de données"), f"""
<h2>{t('Hosts, templates and tags', 'Hôtes, modèles et tags')}</h2>
{table([t('Object', 'Objet'), t('Convention', 'Convention'), t('Example', 'Exemple')],
       [[t('Host name', 'Nom d’hôte'), '&lt;SITE&gt;-&lt;ROLE&gt;-&lt;NN&gt;', 'SITEA-FW-01, HQ-CORE-02'],
        [t('Host group', 'Groupe d’hôtes'), t('by site and by role', 'par site et par rôle'), 'Sites/SITE-A · Roles/Firewall'],
        [t('Templates', 'Modèles'), t('vendor template + local overrides template', 'modèle constructeur + modèle de surcharges locales'), 'FortiGate by SNMP + TPL-Local-FW'],
        [t('Tags', 'Tags'), 'site · role · criticality', 'site=A · role=firewall · crit=high'],
        [t('User macros', 'Macros utilisateur'), t('thresholds per host or group', 'seuils par hôte ou par groupe'), '{$IF.UTIL.MAX}=90 · {$CPU.UTIL.CRIT}=85']])}
<p>{t('Thresholds live in macros, not in triggers: a small WAN link can get a different limit without copying the whole template.', 'Les seuils vivent dans des macros, pas dans les déclencheurs : un petit lien WAN peut avoir une autre limite sans copier tout le modèle.')}</p>""")

    X["severity"] = (t("Severity matrix", "Matrice de sévérité"), f"""
<h2>{t('From severity to ticket priority', 'De la sévérité à la priorité du ticket')}</h2>
{table([t('Zabbix severity', 'Sévérité Zabbix'), t('Example', 'Exemple'), t('GLPI urgency / impact', 'Urgence / impact GLPI'), t('Priority', 'Priorité'), t('Target to acknowledge', 'Objectif d’acquittement'), t('Notification', 'Notification')],
       [['Disaster', t('Site unreachable', 'Site injoignable'), t('Very high / High', 'Très haute / Haut'), 'P1', '15 min', t('Ticket + SMS to on-call', 'Ticket + SMS à l’astreinte')],
        ['High', t('BGP / IPsec peer down', 'Pair BGP / IPsec tombé'), t('High / Medium', 'Haute / Moyen'), 'P1', '15 min', t('Ticket', 'Ticket')],
        ['Average', t('Link saturated, SLA failed', 'Lien saturé, SLA en échec'), t('Medium / Medium', 'Moyenne / Moyen'), 'P2–P3', t('1 h', '1 h'), t('Ticket', 'Ticket')],
        ['Warning', t('CPU high, STP change', 'CPU élevé, changement STP'), '—', '—', '—', t('Dashboard only', 'Tableau de bord seulement')],
        ['Information', t('Config backup done', 'Sauvegarde de config faite'), '—', '—', '—', t('Log only', 'Journal seulement')]])}
{note(t('Acknowledgement targets are the internal objectives used for the weekly review, not contractual SLAs.', 'Les objectifs d’acquittement sont des cibles internes utilisées pour la revue hebdomadaire, pas des SLA contractuels.'))}""")

    X["dependencies"] = (t("Dependencies", "Dépendances"), f"""
<h2>{t('Dependencies and maintenance', 'Dépendances et maintenances')}</h2>
{steps([(t('Site edge', 'Bordure du site'), t('<code>SITEA-FW-01 unreachable</code>: the parent trigger.', '<code>SITEA-FW-01 injoignable</code> : le déclencheur parent.')),
        (t('Site core', 'Cœur du site'), t('<code>SITEA-CORE-01 unreachable</code> depends on the firewall trigger.', '<code>SITEA-CORE-01 injoignable</code> dépend du déclencheur du pare-feu.')),
        (t('Access and servers', 'Accès et serveurs'), t('Every access switch and server depends on the core trigger.', 'Chaque switch d’accès et serveur dépend du déclencheur du cœur.')),
        (t('Result', 'Résultat'), t('When the firewall is down, only its trigger fires and opens a ticket; children stay silent until it recovers.', 'Quand le pare-feu est tombé, seul son déclencheur s’active et ouvre un ticket ; les enfants restent silencieux jusqu’au retour.'))])}
<p>{t('<strong>Maintenance windows</strong> are created per change, selected by tag (for example <code>site=A</code>), "with data collection": graphs keep recording but no ticket is opened.', '<strong>Les maintenances</strong> sont créées par changement, sélectionnées par tag (par exemple <code>site=A</code>), « avec collecte de données » : les graphes continuent mais aucun ticket n’est ouvert.')}</p>""")

    X["glpi"] = (t("GLPI integration", "Intégration GLPI"), f"""
<h2>{t('GLPI integration (webhook)', 'Intégration GLPI (webhook)')}</h2>
<p>{t('A Zabbix webhook media type runs a short script. On a problem it opens a ticket and returns its ID as an event tag; on recovery it reads that tag, adds a follow-up and solves the ticket.', 'Un type de média webhook Zabbix exécute un court script. Sur un problème, il ouvre un ticket et renvoie son ID en tag d’événement ; au retour, il lit ce tag, ajoute un suivi et résout le ticket.')}</p>
{code('Zabbix webhook · JavaScript (simplified)', '''
var p = JSON.parse(value);
var api = p.glpi_url + '/apirest.php';
var req = new HttpRequest();
req.addHeader('Content-Type: application/json');
req.addHeader('App-Token: ' + p.app_token);

// 1. open a session
req.addHeader('Authorization: user_token ' + p.user_token);
var session = JSON.parse(req.get(api + '/initSession')).session_token;
req.clearHeader();
req.addHeader('Content-Type: application/json');
req.addHeader('App-Token: ' + p.app_token);
req.addHeader('Session-Token: ' + session);

if (p.event_value === '1') {
    // 2a. problem: create the ticket
    var body = { input: {
        name: '[' + p.severity + '] ' + p.host + ': ' + p.subject,
        content: p.message + '\\nGraph: ' + p.graph_url,
        urgency: p.urgency, impact: p.impact,
        itilcategories_id: p.category_id
    }};
    var id = JSON.parse(req.post(api + '/Ticket', JSON.stringify(body))).id;
    return JSON.stringify({ tags: { glpi_ticket: String(id) } });
} else {
    // 2b. recovery: follow-up, then solve (status 5)
    var t = p.glpi_ticket;
    req.post(api + '/Ticket/' + t + '/ITILFollowup',
        JSON.stringify({ input: { itemtype: 'Ticket', items_id: t, content: 'Recovered: ' + p.message } }));
    req.put(api + '/Ticket/' + t, JSON.stringify({ input: { status: 5 } }));
    return 'OK';
}''')}
{table([t('Webhook parameter', 'Paramètre du webhook'), t('Zabbix macro', 'Macro Zabbix')],
       [['host', '<code>{HOST.NAME}</code>'], ['severity', '<code>{EVENT.SEVERITY}</code>'], ['event_value', '<code>{EVENT.VALUE}</code> (1 = problem, 0 = recovery)'],
        ['subject / message', '<code>{ALERT.SUBJECT}</code> / <code>{ALERT.MESSAGE}</code>'], ['glpi_ticket', '<code>{EVENT.TAGS.glpi_ticket}</code>']])}
{note(t('Tokens are stored as secret macros, never in the script. If GLPI does not answer, Zabbix retries three times, then falls back to email.', 'Les jetons sont stockés en macros secrètes, jamais dans le script. Si GLPI ne répond pas, Zabbix réessaie trois fois puis bascule sur l’e-mail.'))}""")

    X["prtg"] = (t("PRTG sensors", "Capteurs PRTG"), f"""
<h2>{t('PRTG: WAN and cloud sensors', 'PRTG : capteurs WAN et cloud')}</h2>
{table([t('Sensor', 'Capteur'), t('Target', 'Cible'), t('Interval', 'Intervalle'), t('Down / warning when', 'Erreur / avertissement si')],
       [[t('Ping', 'Ping'), t('Each ISP gateway, each tunnel far end', 'Chaque passerelle FAI, chaque extrémité de tunnel'), '30 s', t('loss &gt; 20 % / latency &gt; 80 ms', 'pertes &gt; 20 % / latence &gt; 80 ms')],
        [t('SNMP traffic', 'Trafic SNMP'), t('wan1, wan2 and tunnel interfaces', 'wan1, wan2 et interfaces tunnel'), '60 s', t('&gt; 85 % for 15 min', '&gt; 85 % pendant 15 min')],
        [t('SNMP custom (FortiGate)', 'SNMP personnalisé (FortiGate)'), t('IPsec tunnel status, SD-WAN member state', 'État des tunnels IPsec, état des membres SD-WAN'), '60 s', t('tunnel down / member dead', 'tunnel tombé / membre mort')],
        ['HTTP', t('Cloud application endpoints', 'Points d’accès des applications cloud'), '60 s', t('non-200 or &gt; 2 s', 'non-200 ou &gt; 2 s')]])}
<p>{t('PRTG notifications reach GLPI through its mail collector, with the same subject format, so WAN incidents land in the same queue.', 'Les notifications PRTG arrivent dans GLPI via son collecteur de mails, avec le même format d’objet : les incidents WAN arrivent dans la même file.')}</p>""")

    X["dashboards"] = (t("NOC dashboards", "Tableaux NOC"), f"""
<h2>{t('NOC dashboards', 'Tableaux de bord NOC')}</h2>
{table([t('View', 'Vue'), t('Shows', 'Affiche'), t('Used for', 'Sert à')],
       [[t('Site map', 'Carte des sites'), t('Each site coloured by its worst active problem', 'Chaque site coloré selon son pire problème actif'), t('First glance at shift start', 'Premier coup d’œil en début de poste')],
        [t('Active problems', 'Problèmes actifs'), t('Unacknowledged first, with ticket number', 'Non acquittés en premier, avec numéro de ticket'), t('Working the queue', 'Traiter la file')],
        [t('WAN links', 'Liens WAN'), t('Utilisation, latency and loss per ISP link', 'Utilisation, latence et pertes par lien FAI'), t('Spotting degraded links before users do', 'Repérer les liens dégradés avant les utilisateurs')],
        [t('Weekly report', 'Rapport hebdomadaire'), t('Top 10 recurring triggers, MTTA, MTTR', 'Top 10 des déclencheurs récurrents, MTTA, MTTR'), t('The Monday review', 'La revue du lundi')]])}""")

    X["runbooks"] = (t("Alert runbooks", "Procédures d’alerte"), f"""
<h2>{t('Runbook linked from every ticket', 'Procédure liée à chaque ticket')}</h2>
{table([t('Alert', 'Alerte'), t('First actions', 'Premières actions'), t('Escalate when', 'Escalader si')],
       [[t('Site unreachable', 'Site injoignable'), t('Check both ISP sensors in PRTG; call the site contact; check the ISP status page', 'Vérifier les deux capteurs FAI dans PRTG ; appeler le contact du site ; consulter l’état du FAI'), t('Both links down &gt; 15 min', 'Les deux liens tombés &gt; 15 min')],
        [t('BGP / IPsec peer down', 'Pair BGP / IPsec tombé'), '<code>diagnose vpn tunnel list</code> · <code>get router info bgp summary</code>', t('Tunnel does not rebuild after a flush', 'Le tunnel ne remonte pas après un flush')],
        [t('Interface saturated', 'Interface saturée'), t('Top talkers in FortiAnalyzer; check if a backup or update is running', 'Top talkers dans FortiAnalyzer ; vérifier si une sauvegarde ou mise à jour tourne'), t('Business traffic affected', 'Trafic métier impacté')],
        [t('CRC / input errors', 'Erreurs CRC / en entrée'), t('Check cable and SFP; compare both ends', 'Vérifier câble et SFP ; comparer les deux extrémités'), t('Errors keep rising after a patch change', 'Les erreurs augmentent encore après changement de jarretière')]])}""")

    X["tuning"] = (t("Noise reduction", "Réduction du bruit"), f"""
<h2>{t('How the noise was reduced', 'Comment le bruit a été réduit')}</h2>
{steps([(t('Measure', 'Mesurer'), t('Export one month of events; rank triggers by count.', 'Exporter un mois d’événements ; classer les déclencheurs par nombre.')),
        (t('Remove or downgrade', 'Supprimer ou rétrograder'), t('Anything nobody acts on becomes Warning (dashboard only) or is disabled.', 'Tout ce sur quoi personne n’agit devient Warning (tableau de bord seulement) ou est désactivé.')),
        (t('Add hysteresis', 'Ajouter de l’hystérésis'), t('Recovery thresholds below problem thresholds; averages over minutes, not single samples.', 'Seuils de retour sous les seuils de déclenchement ; moyennes sur plusieurs minutes, pas des valeurs isolées.')),
        (t('Add dependencies', 'Ajouter des dépendances'), t('Topology-based parent triggers for every site.', 'Déclencheurs parents basés sur la topologie pour chaque site.')),
        (t('Review weekly', 'Revoir chaque semaine'), t('Top recurring tickets discussed every Monday; each one gets a root-cause fix or a threshold change.', 'Les tickets récurrents discutés chaque lundi ; chacun reçoit une correction de cause ou un ajustement de seuil.'))])}""")

    X["tests"] = (t("Test plan", "Plan de tests"), f"""
<h2>{t('Testing the alert chain', 'Tester la chaîne d’alerte')}</h2>
{table(['ID', t('Test', 'Test'), t('Expected', 'Attendu')],
       [['TC-01', t('Shut a monitored interface', 'Couper une interface supervisée'), t('Trigger fires, GLPI ticket created with the right priority and graph link', 'Déclencheur actif, ticket GLPI créé avec la bonne priorité et le lien de graphe')],
        ['TC-02', t('Bring it back', 'La rétablir'), t('Follow-up added, ticket solved automatically', 'Suivi ajouté, ticket résolu automatiquement')],
        ['TC-03', t('Power off a site firewall (lab)', 'Éteindre le pare-feu d’un site (lab)'), t('One ticket for the firewall, none for devices behind it', 'Un ticket pour le pare-feu, aucun pour les équipements derrière')],
        ['TC-04', t('Same test inside a maintenance window', 'Même test pendant une maintenance'), t('No ticket, data still collected', 'Aucun ticket, données toujours collectées')],
        ['TC-05', t('Saturate a link for 15 minutes', 'Saturer un lien pendant 15 minutes'), t('One P3 ticket, no flapping while near the threshold', 'Un ticket P3, sans oscillation autour du seuil')],
        ['TC-06', t('Stop GLPI', 'Arrêter GLPI'), t('Three retries, then email fallback', 'Trois nouvelles tentatives, puis repli sur e-mail')],
        ['TC-07', t('SNMPv3 with a wrong password', 'SNMPv3 avec un mauvais mot de passe'), t('No data; "SNMP unavailable" alert on that host', 'Pas de données ; alerte « SNMP indisponible » sur l’hôte')]])}""")

    X["selfmon"] = (t("Monitoring the monitoring", "Superviser la supervision"), f"""
<h2>{t('Who monitors the monitoring?', 'Qui supervise la supervision ?')}</h2>
{bullets([t('<strong>Zabbix server health</strong> (queue, pollers busy, database size) with its own internal template.', '<strong>Santé du serveur Zabbix</strong> (file d’attente, pollers occupés, taille de la base) avec son modèle interne.'),
          t('<strong>PRTG watches Zabbix</strong> (HTTP on the web interface, TCP 10051) and Zabbix watches PRTG: if one dies, the other notices.', '<strong>PRTG surveille Zabbix</strong> (HTTP sur l’interface web, TCP 10051) et Zabbix surveille PRTG : si l’un tombe, l’autre le voit.'),
          t('<strong>Daily heartbeat ticket</strong>: a test trigger opens and closes a low-priority GLPI ticket every morning. If it is missing, the chain is broken.', '<strong>Ticket heartbeat quotidien</strong> : un déclencheur de test ouvre et ferme un ticket GLPI de basse priorité chaque matin. S’il manque, la chaîne est cassée.')])}""")

    X["outputs"] = (t("Verification outputs", "Sorties de vérification"), f"""
<h2>{t('Checks from the Zabbix server', 'Vérifications depuis le serveur Zabbix')}</h2>
{code('snmpwalk · SNMPv3 authPriv test', '''
$ snmpwalk -v3 -l authPriv -u zabbix -a SHA -A '********' -x AES -X '********' \\
    10.10.50.2 1.3.6.1.2.1.1
SNMPv2-MIB::sysDescr.0 = STRING: Cisco IOS Software, C2960X Software ...
SNMPv2-MIB::sysUpTime.0 = Timeticks: (98234511) 11 days, 8:52:25.11
SNMPv2-MIB::sysName.0 = STRING: HQ-ACC-01''')}
{code(t('GLPI ticket created by the webhook', 'Ticket GLPI créé par le webhook'), '''
#4821  [Disaster] SITEB-FW-01: ISP-1 SLA down
Category : Network > WAN        Urgency: Very high   Impact: High   Priority: P1
Assigned : Network team         Status : Processing (assigned)
Content  : Member wan1 out of SLA (loss 100 %) since 02:14:07
           Graph: https://zabbix.local/history.php?itemids[]=48210
Follow-up: 02:21:44 Recovered: member wan1 back in SLA   → Status: Solved''')}""")

    X["troubleshooting"] = (t("Troubleshooting", "Dépannage"), f"""
<h2>{t('Troubleshooting the monitoring', 'Dépanner la supervision')}</h2>
{table([t('Symptom', 'Symptôme'), t('Check', 'Vérification'), t('Likely cause → fix', 'Cause probable → correction')],
       [[t('SNMPv3 timeout', 'Timeout SNMPv3'), t('snmpwalk from the server', 'snmpwalk depuis le serveur'), t('ACL on the device, wrong user or auth/priv protocol → align with the device config', 'ACL sur l’équipement, mauvais utilisateur ou protocole auth/priv → aligner sur la config de l’équipement')],
        [t('Trigger fired, no ticket', 'Déclencheur actif, pas de ticket'), t('Zabbix → Reports → Action log', 'Zabbix → Rapports → Journal des actions'), t('Webhook error (token, URL) or action conditions not matching the tags', 'Erreur de webhook (jeton, URL) ou conditions d’action ne correspondant pas aux tags')],
        [t('Ticket never closes', 'Le ticket ne se ferme jamais'), t('Event tags of the problem', 'Tags de l’événement'), t('glpi_ticket tag missing → enable "Process tags" on the media type', 'Tag glpi_ticket absent → activer « Process tags » sur le type de média')],
        [t('Graphs with gaps', 'Graphes avec des trous'), t('Zabbix internal: poller busy %', 'Zabbix interne : % de pollers occupés'), t('Too few pollers → raise StartPollers', 'Pas assez de pollers → augmenter StartPollers')]])}""")

    X["lessons"] = (t("Lessons learned", "Retours d’expérience"), f"""
<h2>{t('Lessons learned', 'Retours d’expérience')}</h2>
{bullets([t('An alert nobody acts on is worse than no alert: it trains people to ignore the next one.', 'Une alerte sur laquelle personne n’agit est pire que pas d’alerte : elle apprend à ignorer la suivante.'),
          t('Dependencies matter more than thresholds during a real outage.', 'Pendant une vraie panne, les dépendances comptent plus que les seuils.'),
          t('Put the graph link and the runbook in the ticket: it saves the first five minutes of every incident.', 'Mettre le lien de graphe et la procédure dans le ticket : cela fait gagner les cinq premières minutes de chaque incident.'),
          t('Test the whole chain regularly, including the parts that only matter when something breaks.', 'Tester régulièrement toute la chaîne, y compris les parties qui ne servent qu’en cas de panne.')])}""")

    ORDER = ["overview", "scope", "asis", "requirements", "architecture", "design", "datamodel", "thresholds", "severity", "dependencies", "workflow",
             "glpi", "prtg", "config", "dashboards", "runbooks", "tuning", "tests", "selfmon", "outputs", "troubleshooting", "lessons"]
    sections = [
        ("overview", t("Context", "Contexte"), f"""
<h2>{t('Context &amp; objectives', 'Contexte &amp; objectifs')}</h2>
{note(t('Thresholds and configuration below are representative values from this design, shown for illustration.', 'Les seuils et la configuration ci-dessous sont des valeurs représentatives de cette conception, données à titre d’illustration.'))}
<p>{t('In a multisite network, the problem is rarely a lack of alerts. It is too many emails, no owner and no history. The goal was to turn monitoring into an <strong>incident workflow</strong>: detect, open a ticket, assign, resolve, and close automatically when the problem clears.',
      'Dans un réseau multisite, le problème n’est pas le manque d’alertes, mais trop d’e-mails, sans responsable ni historique. L’objectif : transformer la supervision en <strong>processus d’incident</strong>. Détecter, ouvrir un ticket, affecter, résoudre, et clôturer automatiquement quand le problème disparaît.')}</p>"""),
        ("architecture", "Architecture", f"""
<h2>Architecture</h2>
{topo}
{dcards([(t('collection', 'collecte'), 'Zabbix + SNMPv3', t('authPriv (SHA / AES) on every network device; agents on servers. Templates per device family.', 'authPriv (SHA / AES) sur chaque équipement réseau ; agents sur les serveurs. Modèles par famille d’équipements.')),
          (t('WAN &amp; cloud', 'WAN &amp; cloud'), 'PRTG', t('Ping, SNMP and HTTP sensors on ISP links, IPsec tunnels and cloud endpoints.', 'Capteurs ping, SNMP et HTTP sur les liens FAI, tunnels IPsec et points d’accès cloud.')),
          (t('incident', 'incident'), 'GLPI', t('A webhook creates the ticket via the GLPI REST API, with host, severity and graph link. Recovery adds a follow-up and closes it.', 'Un webhook crée le ticket via l’API REST de GLPI, avec hôte, sévérité et lien vers le graphe. Le retour à la normale ajoute un suivi et le clôture.')),
          (t('noise control', 'anti-bruit'), t('Dependencies &amp; hysteresis', 'Dépendances &amp; hystérésis'), t('If a site router is down, alerts for everything behind it are suppressed. Recovery thresholds sit below problem thresholds to avoid flapping.', 'Si le routeur d’un site tombe, les alertes des équipements derrière lui sont supprimées. Les seuils de retour sont plus bas que les seuils de déclenchement pour éviter les oscillations.'))])}"""),
        ("thresholds", t("Alert design", "Conception des alertes"), f"""
<h2>{t('Alert design', 'Conception des alertes')}</h2>
{table([t('Signal', 'Signal'), t('Problem', 'Déclenchement'), t('Recovery', 'Retour'), t('Severity', 'Sévérité'), 'GLPI'],
       [[t('Device unreachable (ICMP)', 'Équipement injoignable (ICMP)'), t('3 failed checks', '3 échecs consécutifs'), t('1 success', '1 succès'), 'Disaster', t('P1 ticket', 'Ticket P1')],
        [t('BGP / IPsec peer down', 'Pair BGP / IPsec tombé'), t('state ≠ Established', 'état ≠ Established'), 'Established', 'High', t('P1 ticket', 'Ticket P1')],
        [t('SD-WAN SLA failed', 'SLA SD-WAN en échec'), t('member out of SLA', 'membre hors SLA'), t('back in SLA', 'retour dans le SLA'), 'Average', t('P2 ticket', 'Ticket P2')],
        [t('Interface utilisation', 'Utilisation d’interface'), '&gt; 90 % / 10 min', '&lt; 75 %', 'Average', t('P3 ticket', 'Ticket P3')],
        ['CPU', '&gt; 85 % / 5 min', '&lt; 70 %', 'Warning', t('dashboard only', 'tableau de bord')],
        [t('STP topology change', 'Changement de topologie STP'), t('trap received', 'trap reçu'), '—', 'Warning', t('dashboard only', 'tableau de bord')]])}
{code(t('Zabbix trigger expressions (6.x syntax)', 'Expressions de déclencheurs Zabbix (syntaxe 6.x)'), '''
# Interface saturation, with hysteresis via recovery expression
avg(/FG-SITE-A/net.if.in[ifHCInOctets.5],10m) > 0.9 * last(/FG-SITE-A/net.if.speed[ifHighSpeed.5])
# recovery:
avg(/FG-SITE-A/net.if.in[ifHCInOctets.5],10m) < 0.75 * last(/FG-SITE-A/net.if.speed[ifHighSpeed.5])

# Device unreachable: 3 consecutive ICMP failures
max(/FG-SITE-A/icmpping,#3) = 0''')}
<p>{t('Item keys are simplified for readability; in practice they come from the vendor templates.', 'Les clés d’items sont simplifiées pour la lecture ; en pratique elles proviennent des modèles constructeur.')}</p>"""),
        ("workflow", t("Incident workflow", "Processus d’incident"), f"""
<h2>{t('Incident workflow', 'Processus d’incident')}</h2>
{steps([(t('Detect', 'Détecter'), t('Trigger fires in Zabbix (or sensor goes down in PRTG).', 'Un déclencheur s’active dans Zabbix (ou un capteur passe en erreur dans PRTG).')),
        (t('Open', 'Ouvrir'), t('Webhook creates a GLPI ticket: category, priority from severity, host, last values and a link to the graph.', 'Le webhook crée un ticket GLPI : catégorie, priorité selon la sévérité, hôte, dernières valeurs et lien vers le graphe.')),
        (t('Assign &amp; acknowledge', 'Affecter &amp; acquitter'), t('Ticket goes to the network group; acknowledging in Zabbix stops escalation.', 'Le ticket part au groupe réseau ; l’acquittement dans Zabbix stoppe l’escalade.')),
        (t('Resolve', 'Résoudre'), t('When the trigger recovers, a follow-up is added and the ticket is solved automatically.', 'Quand le déclencheur revient à la normale, un suivi est ajouté et le ticket est résolu automatiquement.')),
        (t('Review', 'Analyser'), t('Weekly review of top recurring tickets to fix root causes, not symptoms.', 'Revue hebdomadaire des tickets récurrents pour traiter les causes, pas les symptômes.'))])}"""),
        ("config", "Configuration", f"""
<h2>{t('Device-side configuration', 'Configuration côté équipements')}</h2>
{code('Cisco IOS · SNMPv3 authPriv', '''
snmp-server group NMS v3 priv read NMS-VIEW access ACL-NMS
snmp-server view NMS-VIEW iso included
snmp-server user zabbix NMS v3 auth sha <redacted> priv aes 128 <redacted>
snmp-server host 10.10.50.20 version 3 priv zabbix
snmp-server enable traps snmp linkdown linkup
!
ip access-list standard ACL-NMS
 permit 10.10.50.20''')}
{code('FortiOS · SNMPv3', '''
config system snmp user
    edit "zabbix"
        set notify-hosts 10.10.50.20
        set security-level auth-priv
        set auth-proto sha256
        set auth-pwd ENC ********
        set priv-proto aes256
        set priv-pwd ENC ********
    next
end''')}"""),
    ]
    have = {sid: (sid, lbl, html) for sid, lbl, html in sections}
    for k, (lbl, html) in X.items():
        have[k] = (k, lbl, html)
    return [have[k] for k in ORDER if k in have]


# ═════════════════════════ MPLS L3VPN ═════════════════════════
def mpls(x):
    t = x.t
    topo = topo_svg(
        [("CA1", "CE-A1", "CUST-A · AS65101", 70, 60, "rt"),
         ("CB1", "CE-B1", "CUST-B · AS65201", 70, 240, "rt"),
         ("PE1", "PE1", "lo 10.0.0.1", 210, 150, "rt"),
         ("P1", "P1", t("label switching only", "commutation de labels"), 350, 90, "sw"),
         ("P2", "P2", t("label switching only", "commutation de labels"), 350, 210, "sw"),
         ("RR", "RR", "lo 10.0.0.10 · VPNv4", 350, 20, "sv"),
         ("PE2", "PE2", "lo 10.0.0.2", 490, 150, "rt"),
         ("CA2", "CE-A2", "CUST-A · AS65102", 630, 60, "rt"),
         ("SH", "CE-SH", t("shared services", "services partagés"), 630, 150, "sv"),
         ("CB2", "CE-B2", "CUST-B · AS65202", 630, 240, "rt")],
        [("CA1", "PE1", "eBGP", "h"), ("CB1", "PE1", "eBGP", ""), ("PE1", "P1", "LDP", "h"), ("PE1", "P2", "LDP", "h"),
         ("P1", "PE2", "LDP", "h"), ("P2", "PE2", "LDP", "h"), ("P1", "P2", "", ""), ("RR", "P1", "", "t"),
         ("PE2", "CA2", "eBGP", "h"), ("PE2", "SH", "eBGP", "t"), ("PE2", "CB2", "eBGP", "")],
        w=700, h=280,
        caption=t("Provider core: OSPF + LDP between PE and P routers, MP-BGP VPNv4 sessions from each PE to the route reflector. Customers only see their own VRF.",
                  "Cœur opérateur : OSPF + LDP entre PE et P, sessions MP-BGP VPNv4 de chaque PE vers le route reflector. Chaque client ne voit que sa VRF."))
    # ───────────── extra engineering detail ─────────────
    X = {}
    X["scope"] = (t("Scope", "Périmètre"), f"""
<h2>{t('Lab scope &amp; what it proves', 'Périmètre du lab &amp; ce qu’il démontre')}</h2>
{table([t('Item', 'Élément'), t('Detail', 'Détail')],
       [[t('Platform', 'Plateforme'), t('EVE-NG, Cisco IOS images (IOSv for P/RR, CSR1000v for PEs)', 'EVE-NG, images Cisco IOS (IOSv pour P/RR, CSR1000v pour les PE)')],
        [t('Nodes', 'Nœuds'), t('2 PE · 2 P · 1 route reflector · 5 CE (2 customers × 2 sites + shared services)', '2 PE · 2 P · 1 route reflector · 5 CE (2 clients × 2 sites + services partagés)')],
        [t('Provider AS', 'AS opérateur'), '65000'],
        [t('Customers', 'Clients'), t('CUST-A (AS65101/65102), CUST-B (AS65201/65202), both using 192.168.10.0/24 and 192.168.20.0/24', 'CUST-A (AS65101/65102), CUST-B (AS65201/65202), tous deux en 192.168.10.0/24 et 192.168.20.0/24')],
        [t('Out of scope', 'Hors périmètre'), t('Inter-AS options, MPLS-TE, multicast VPN, IPv6 (6VPE)', 'Inter-AS, MPLS-TE, VPN multicast, IPv6 (6VPE)')]])}
<h3>{t('What this lab demonstrates', 'Ce que ce lab démontre')}</h3>
{bullets([t('How an operator separates customers that use the same addresses.', 'Comment un opérateur sépare des clients qui utilisent les mêmes adresses.'),
          t('Why the core can stay small and stable: P routers never learn customer routes.', 'Pourquoi le cœur reste léger et stable : les P n’apprennent jamais les routes clients.'),
          t('How route targets turn a business rule ("everyone can reach DNS, nobody reaches each other") into routing policy.', 'Comment les route-targets traduisent une règle métier (« tout le monde joint le DNS, personne ne se voit ») en politique de routage.'),
          t('How to troubleshoot a VPN that has routes but drops traffic, the classic MPLS interview question.', 'Comment dépanner un VPN qui a des routes mais perd le trafic, la question d’entretien MPLS classique.')])}""")

    X["requirements"] = (t("Requirements", "Exigences"), f"""
<h2>{t('Requirements', 'Exigences')}</h2>
{table(['ID', t('Requirement', 'Exigence'), t('How it is met', 'Comment elle est satisfaite')],
       [['REQ-01', t('Customer A and B fully isolated', 'Clients A et B totalement isolés'), t('Separate VRFs, distinct route targets', 'VRF séparées, route-targets distincts')],
        ['REQ-02', t('Overlapping customer addressing supported', 'Adressage client chevauchant supporté'), t('Route distinguisher per VRF makes VPNv4 prefixes unique', 'Un RD par VRF rend les préfixes VPNv4 uniques')],
        ['REQ-03', t('Shared services reachable by both customers', 'Services partagés joignables par les deux clients'), t('Extranet RTs + unique NAT pool per customer', 'RT d’extranet + pool NAT unique par client')],
        ['REQ-04', t('Core carries no customer routes', 'Le cœur ne transporte aucune route client'), t('Customer routes only in MP-BGP on PEs; P routers switch labels', 'Routes clients seulement dans MP-BGP sur les PE ; les P commutent des labels')],
        ['REQ-05', t('Adding a PE needs one BGP session', 'Ajouter un PE = une session BGP'), t('VPNv4 route reflector', 'Route reflector VPNv4')],
        ['REQ-06', t('Core link failure recovers without manual action', 'Une panne de lien du cœur se rétablit sans intervention'), t('Two P routers, OSPF + BFD, LDP-IGP sync', 'Deux P, OSPF + BFD, synchronisation LDP-IGP')],
        ['REQ-07', t('A customer cannot flood the PE with routes', 'Un client ne peut pas saturer le PE de routes'), t('maximum-prefix on every PE-CE session', 'maximum-prefix sur chaque session PE-CE')]])}""")

    X["addressing"] = (t("Addressing plan", "Plan d’adressage"), f"""
<h2>{t('Addressing plan (LLD)', 'Plan d’adressage (LLD)')}</h2>
<h3>{t('Provider core', 'Cœur opérateur')}</h3>
{table([t('Node', 'Nœud'), t('Role', 'Rôle'), 'Loopback0 (/32)', t('Core links', 'Liens du cœur')],
       [['PE1', 'PE', '10.0.0.1', 'P1 10.1.11.0/30 · P2 10.1.12.0/30'],
        ['PE2', 'PE', '10.0.0.2', 'P1 10.1.21.0/30 · P2 10.1.22.0/30'],
        ['P1', 'P', '10.0.0.11', 'P2 10.1.100.0/30 · RR 10.1.110.0/30'],
        ['P2', 'P', '10.0.0.12', '—'],
        ['RR', t('VPNv4 route reflector', 'Route reflector VPNv4'), '10.0.0.10', t('single-homed to P1 (lab)', 'raccordé à P1 seul (lab)')]])}
<h3>{t('Customer edge', 'Bord client')}</h3>
{table(['CE', 'VRF', 'AS', t('PE-CE link', 'Lien PE-CE'), 'LAN', t('NAT pool (to shared services)', 'Pool NAT (vers services partagés)')],
       [['CE-A1', 'CUST-A', '65101', '172.16.11.0/30 (PE1)', '192.168.10.0/24', '100.64.1.0/28'],
        ['CE-A2', 'CUST-A', '65102', '172.16.21.0/30 (PE2)', '192.168.20.0/24', '100.64.1.16/28'],
        ['CE-B1', 'CUST-B', '65201', '172.16.12.0/30 (PE1)', '192.168.10.0/24', '100.64.2.0/28'],
        ['CE-B2', 'CUST-B', '65202', '172.16.22.0/30 (PE2)', '192.168.20.0/24', '100.64.2.16/28'],
        ['CE-SH', 'SHARED', '65900', '172.16.23.0/30 (PE2)', '10.90.0.0/24', '—']])}
{note(t('The 100.64.0.0/10 range (shared address space, RFC 6598) is used for the NAT pools so it can never clash with either customer’s private addressing.', 'La plage 100.64.0.0/10 (espace d’adressage partagé, RFC 6598) sert aux pools NAT : elle ne peut entrer en conflit avec l’adressage privé d’aucun client.'))}""")

    X["controlplane"] = (t("Control plane", "Plan de contrôle"), f"""
<h2>{t('Control plane: how a customer route travels', 'Plan de contrôle : le trajet d’une route client')}</h2>
{steps([(t('CE-A2 → PE2 (eBGP)', 'CE-A2 → PE2 (eBGP)'), t('CE-A2 advertises 192.168.20.0/24. PE2 installs it in VRF CUST-A.', 'CE-A2 annonce 192.168.20.0/24. PE2 l’installe dans la VRF CUST-A.')),
        (t('PE2 turns it into a VPNv4 route', 'PE2 en fait une route VPNv4'), t('Adds RD 65000:101 → <code>65000:101:192.168.20.0/24</code>, attaches RT 65000:101, allocates a VPN label (e.g. 24) and sets next hop 10.0.0.2.', 'Ajoute le RD 65000:101 → <code>65000:101:192.168.20.0/24</code>, pose le RT 65000:101, alloue un label VPN (ex. 24) et fixe le next hop 10.0.0.2.')),
        (t('PE2 → RR (iBGP VPNv4)', 'PE2 → RR (iBGP VPNv4)'), t('The RR keeps every VPNv4 route (it has no VRFs, so no RT filtering) and reflects it to PE1 without changing the next hop.', 'Le RR garde toutes les routes VPNv4 (il n’a pas de VRF, donc pas de filtrage RT) et la réfléchit vers PE1 sans changer le next hop.')),
        (t('PE1 imports by route target', 'PE1 importe selon le route-target'), t('RT 65000:101 matches the import list of VRF CUST-A only. CUST-B never sees it.', 'Le RT 65000:101 ne correspond qu’à la liste d’import de la VRF CUST-A. CUST-B ne la voit jamais.')),
        (t('PE1 → CE-A1 (eBGP)', 'PE1 → CE-A1 (eBGP)'), t('The RD is stripped, CE-A1 learns a plain 192.168.20.0/24 via PE1.', 'Le RD est retiré, CE-A1 apprend un simple 192.168.20.0/24 via PE1.'))])}""")

    X["dataplane"] = (t("Data plane", "Plan de données"), f"""
<h2>{t('Data plane: one packet, two labels', 'Plan de données : un paquet, deux labels')}</h2>
<p>{t('A packet from CE-A1 (192.168.10.5) to CE-A2 (192.168.20.5):', 'Un paquet de CE-A1 (192.168.10.5) vers CE-A2 (192.168.20.5) :')}</p>
{table([t('Hop', 'Saut'), t('Label stack', 'Pile de labels'), t('What happens', 'Ce qui se passe')],
       [['CE-A1 → PE1', t('none (plain IP)', 'aucun (IP simple)'), t('Arrives on the VRF CUST-A interface', 'Arrive sur l’interface de la VRF CUST-A')],
        ['PE1 → P1', '[LDP 18 | VPN 24]', t('PE1 pushes the VPN label learned via MP-BGP, then the LDP label that reaches 10.0.0.2', 'PE1 empile le label VPN appris par MP-BGP, puis le label LDP qui mène à 10.0.0.2')],
        ['P1 → PE2', '[VPN 24]', t('P1 is the penultimate hop: it pops the outer label (PHP). It never looks at the customer IP.', 'P1 est l’avant-dernier saut : il retire le label externe (PHP). Il ne regarde jamais l’IP client.')],
        ['PE2 → CE-A2', t('none (plain IP)', 'aucun (IP simple)'), t('Label 24 tells PE2 which VRF to use: CUST-A. Forwarded to CE-A2.', 'Le label 24 indique à PE2 la VRF à utiliser : CUST-A. Transmis à CE-A2.')]])}
{note(t('This is why "routes are present but traffic is dropped" happens: the VPN label is fine (BGP), but the outer LDP label to the next hop is missing. Always check the LSP to the BGP next hop first.', 'C’est pourquoi on voit « les routes sont là mais le trafic est perdu » : le label VPN est correct (BGP), mais le label LDP externe vers le next hop manque. Toujours vérifier d’abord le LSP vers le next hop BGP.'))}""")

    X["rtpolicy"] = (t("Reachability matrix", "Matrice de joignabilité"), f"""
<h2>{t('Who can reach whom', 'Qui peut joindre qui')}</h2>
{table([t('From \\ To', 'De \\ Vers'), 'CUST-A', 'CUST-B', 'SHARED'],
       [['CUST-A', '<span style="color:var(--green)">✓</span>', '<span style="color:var(--red)">✗</span>', '<span style="color:var(--green)">✓ ' + t('via NAT pool', 'via pool NAT') + '</span>'],
        ['CUST-B', '<span style="color:var(--red)">✗</span>', '<span style="color:var(--green)">✓</span>', '<span style="color:var(--green)">✓ ' + t('via NAT pool', 'via pool NAT') + '</span>'],
        ['SHARED', t('replies only', 'réponses seulement'), t('replies only', 'réponses seulement'), '<span style="color:var(--green)">✓</span>']])}
{note(t('<strong>Design pitfall I hit:</strong> my first version let the shared VRF import both customers’ full routes. Both customers use 192.168.10.0/24, so the shared VRF received two identical prefixes and could only answer one customer. The fix: each CE translates traffic to shared services into its own 100.64.x.x pool, and the PE attaches the extranet RT 65000:901 to that pool only, using an export map.', '<strong>Piège de conception rencontré :</strong> ma première version faisait importer à la VRF partagée toutes les routes des deux clients. Les deux utilisent 192.168.10.0/24 : la VRF partagée recevait deux préfixes identiques et ne pouvait répondre qu’à un client. La correction : chaque CE traduit le trafic vers les services partagés dans son propre pool 100.64.x.x, et le PE pose le RT d’extranet 65000:901 uniquement sur ce pool, via une export map.'))}""")

    X["pece"] = (t("PE-CE routing", "Routage PE-CE"), f"""
<h2>{t('PE-CE routing: why eBGP', 'Routage PE-CE : pourquoi eBGP')}</h2>
{table([t('Option', 'Option'), t('Pros', 'Avantages'), t('Cons', 'Inconvénients'), t('Choice', 'Choix')],
       [[t('Static routes', 'Routes statiques'), t('Simple, no protocol on the CE', 'Simple, aucun protocole sur le CE'), t('No failure detection, manual changes', 'Pas de détection de panne, changements manuels'), '—'],
        ['OSPF', t('Familiar to enterprise teams', 'Connu des équipes entreprise'), t('Sham-links and domain-ID subtleties, less policy control', 'Subtilités sham-link et domain-ID, moins de contrôle'), '—'],
        ['eBGP', t('Clear policy, max-prefix protection, scales, standard for operators', 'Politique claire, protection max-prefix, évolutif, standard opérateur'), t('CE must run BGP', 'Le CE doit faire du BGP'), '<span style="color:var(--green)">✓</span>']])}
<p>{t('Each customer site uses its own private AS here. If a customer used the same AS on every site, the PE would need <code>as-override</code> (or the CE <code>allowas-in</code>), otherwise BGP loop prevention would drop the routes.', 'Chaque site client a ici son propre AS privé. Si un client utilisait le même AS sur tous ses sites, il faudrait <code>as-override</code> sur le PE (ou <code>allowas-in</code> sur le CE), sinon la protection anti-boucle de BGP rejetterait les routes.')}</p>""")

    X["core"] = (t("Core hardening", "Durcissement du cœur"), f"""
<h2>{t('Core design &amp; hardening', 'Conception &amp; durcissement du cœur')}</h2>
{table([t('Topic', 'Sujet'), t('Setting', 'Réglage'), t('Why', 'Pourquoi')],
       [[t('Loopbacks', 'Loopbacks'), t('/32, advertised in OSPF', '/32, annoncées dans OSPF'), t('LDP binds labels to the exact BGP next hop', 'LDP associe les labels au next hop BGP exact')],
        [t('Label allocation', 'Allocation des labels'), '<code>mpls ldp label allocate global host-routes</code>', t('Labels only for loopbacks: smaller label tables', 'Labels uniquement pour les loopbacks : tables plus petites')],
        ['LDP-IGP sync', '<code>mpls ldp sync</code> ' + t('under OSPF', 'sous OSPF'), t('OSPF avoids a link until LDP is up on it: no black hole after a link comes back', 'OSPF évite un lien tant que LDP n’y est pas actif : pas de trou noir au retour d’un lien')],
        [t('Failure detection', 'Détection de panne'), t('BFD 150 ms × 3 on core links', 'BFD 150 ms × 3 sur les liens du cœur'), t('Sub-second reroute around a failed P link', 'Contournement en moins d’une seconde d’un lien P en panne')],
        ['MTU', t('Core interfaces 1530, <code>mpls mtu</code> 1508', 'Interfaces du cœur à 1530, <code>mpls mtu</code> 1508'), t('Two labels add 8 bytes; customers keep a 1500-byte MTU', 'Deux labels ajoutent 8 octets ; les clients gardent une MTU de 1500')],
        [t('TTL propagation', 'Propagation du TTL'), '<code>no mpls ip propagate-ttl forwarded</code>', t('Customers do not see provider hops in traceroute', 'Les clients ne voient pas les sauts opérateur dans un traceroute')]])}""")

    X["cesec"] = (t("Edge security", "Sécurité en bordure"), f"""
<h2>{t('Protecting the PE from customers', 'Protéger le PE des clients')}</h2>
{code('PE1 · per-customer BGP protection', '''
router bgp 65000
 address-family ipv4 vrf CUST-A
  neighbor 172.16.11.2 remote-as 65101
  neighbor 172.16.11.2 password 7 ********
  neighbor 172.16.11.2 maximum-prefix 100 80 restart 5
  neighbor 172.16.11.2 prefix-list PL-CUST-A-IN in
  neighbor 172.16.11.2 activate
 exit-address-family
!
ip prefix-list PL-CUST-A-IN seq 10 permit 192.168.0.0/16 le 24
ip prefix-list PL-CUST-A-IN seq 20 permit 100.64.1.0/24 le 28''')}
{bullets([t('<strong>MD5 password</strong> on each PE-CE session.', '<strong>Mot de passe MD5</strong> sur chaque session PE-CE.'),
          t('<strong>maximum-prefix 100</strong>: warning at 80 %, session reset at 100 %, automatic retry after 5 minutes.', '<strong>maximum-prefix 100</strong> : alerte à 80 %, session coupée à 100 %, nouvelle tentative après 5 minutes.'),
          t('<strong>Inbound prefix list</strong>: a customer can only announce its own ranges, never a default route into the VPN.', '<strong>Prefix-list en entrée</strong> : un client n’annonce que ses propres plages, jamais de route par défaut dans le VPN.')])}""")

    X["extranetcfg"] = (t("Extranet config", "Config extranet"), f"""
<h2>{t('Extranet configuration', 'Configuration de l’extranet')}</h2>
{code('PE1 · export map: only the NAT pool gets the extranet RT', '''
ip prefix-list PL-A-NATPOOL seq 10 permit 100.64.1.0/24 le 28
!
route-map RM-CUST-A-EXPORT permit 10
 match ip address prefix-list PL-A-NATPOOL
 set extcommunity rt 65000:101 65000:901
route-map RM-CUST-A-EXPORT permit 20
!
vrf definition CUST-A
 address-family ipv4
  export map RM-CUST-A-EXPORT''')}
{code('PE2 · shared-services VRF', '''
vrf definition SHARED
 rd 65000:900
 address-family ipv4
  route-target export 65000:900
  route-target import 65000:901''')}
{code('CE-A1 · NAT towards shared services only', '''
ip access-list extended ACL-TO-SHARED
 permit ip 192.168.10.0 0.0.0.255 10.90.0.0 0.0.0.255
!
ip nat pool POOL-SHARED 100.64.1.1 100.64.1.14 netmask 255.255.255.240
ip nat inside source list ACL-TO-SHARED pool POOL-SHARED overload''')}""")

    X["qos"] = (t("QoS", "QoS"), f"""
<h2>{t('QoS across the core', 'QoS à travers le cœur')}</h2>
{table([t('Customer DSCP', 'DSCP client'), t('Class', 'Classe'), t('MPLS EXP (imposed on PE)', 'EXP MPLS (posé sur le PE)'), t('Core treatment', 'Traitement dans le cœur')],
       [['EF (46)', t('Voice', 'Voix'), '5', t('Priority queue, 20 % max', 'File prioritaire, 20 % max')],
        ['AF31 (26)', t('Business', 'Métier'), '3', t('40 % guaranteed', '40 % garantis')],
        ['0', t('Default', 'Par défaut'), '0', t('Remaining bandwidth', 'Bande passante restante')]])}
<p>{t('The ingress PE copies the customer’s marking into the EXP bits (uniform with the customer’s DSCP preserved inside), so P routers can queue packets without looking at the IP header.', 'Le PE d’entrée recopie le marquage client dans les bits EXP (le DSCP client est conservé à l’intérieur) : les P peuvent mettre en file sans regarder l’en-tête IP.')}</p>""")

    X["outputs"] = (t("Verification outputs", "Sorties de vérification"), f"""
<h2>{t('What the verification looks like', 'À quoi ressemble la vérification')}</h2>
{code('PE1 · VPNv4 table, CUST-A', '''
PE1# show bgp vpnv4 unicast vrf CUST-A
     Network          Next Hop      Metric LocPrf Weight Path
Route Distinguisher: 65000:101 (default for vrf CUST-A)
 *>  192.168.10.0     172.16.11.2        0             0 65101 i
 *>i 192.168.20.0     10.0.0.2           0    100      0 65102 i
 *>i 10.90.0.0/24     10.0.0.2           0    100      0 65900 i
 *>  100.64.1.0/28    172.16.11.2        0             0 65101 i''')}
{code('PE1 · labels towards PE2', '''
PE1# show mpls forwarding-table 10.0.0.2 32
Local  Outgoing  Prefix          Bytes Label  Outgoing   Next Hop
Label  Label     or Tunnel Id    Switched     interface
17     18        10.0.0.2/32     48210        Gi0/1      10.1.11.2''')}
{code('CE-A1 → CE-A2 through the provider', '''
PE1# traceroute vrf CUST-A 192.168.20.5
  1 10.1.11.2 [MPLS: Labels 18/24 Exp 0] 4 msec
  2 172.16.21.1 [MPLS: Label 24 Exp 0] 3 msec
  3 172.16.21.2 2 msec''')}""")

    X["failures"] = (t("Failure scenarios", "Scénarios de panne"), f"""
<h2>{t('Failure scenarios tested', 'Scénarios de panne testés')}</h2>
{table([t('Failure', 'Panne'), t('What reacts', 'Ce qui réagit'), t('Customer impact (lab)', 'Impact client (lab)')],
       [[t('PE1–P1 link down', 'Lien PE1–P1 coupé'), t('BFD → OSPF reroutes via P2, LDP labels already there', 'BFD → OSPF repasse par P2, labels LDP déjà présents'), t('Sub-second loss', 'Perte de moins d’une seconde')],
        [t('P1 node down', 'Nœud P1 en panne'), t('Same as above; RR loses its only path', 'Idem ; le RR perd son seul chemin'), t('Traffic OK; no new routes until RR is back (lab RR is single-homed)', 'Trafic OK ; plus de nouvelles routes tant que le RR n’est pas revenu (RR du lab raccordé une seule fois)')],
        [t('Route reflector down', 'Route reflector en panne'), t('PEs keep their routes until the BGP hold time expires', 'Les PE gardent leurs routes jusqu’à expiration du hold time BGP'), t('Forwarding continues, then routes age out: needs a second RR in production', 'Le transfert continue, puis les routes expirent : un second RR est nécessaire en production')],
        [t('LDP down on one link, OSPF up', 'LDP tombé sur un lien, OSPF actif'), t('Without LDP sync: black hole. With sync: OSPF avoids the link', 'Sans sync LDP : trou noir. Avec sync : OSPF évite le lien'), t('None once sync was enabled', 'Aucun une fois la sync activée')],
        [t('Customer floods 500 routes', 'Un client annonce 500 routes'), t('maximum-prefix resets that session only', 'maximum-prefix coupe seulement cette session'), t('Other customers unaffected', 'Les autres clients ne sont pas touchés')]])}""")

    X["addsite"] = (t("Adding a site", "Ajouter un site"), f"""
<h2>{t('Runbook: adding a customer site', 'Procédure : ajouter un site client')}</h2>
{steps([(t('Allocate', 'Allouer'), t('Next /30 for the PE-CE link, the site’s LAN, a /28 from the customer’s NAT block, a private AS.', 'Le /30 suivant pour le lien PE-CE, le LAN du site, un /28 du bloc NAT du client, un AS privé.')),
        (t('PE: attach the interface to the VRF', 'PE : rattacher l’interface à la VRF'), t('<code>vrf forwarding CUST-x</code> before the IP address (otherwise the IP is removed).', '<code>vrf forwarding CUST-x</code> avant l’adresse IP (sinon l’IP est supprimée).')),
        (t('PE: BGP neighbor in the VRF', 'PE : voisin BGP dans la VRF'), t('Password, maximum-prefix, inbound prefix list.', 'Mot de passe, maximum-prefix, prefix-list en entrée.')),
        (t('CE: BGP + NAT', 'CE : BGP + NAT'), t('Advertise LAN and NAT pool; NAT only towards shared services.', 'Annoncer LAN et pool NAT ; NAT uniquement vers les services partagés.')),
        (t('Verify', 'Vérifier'), t('Route present on the remote PE, ping to the other site, ping to DNS, and a failed ping to the other customer.', 'Route présente sur le PE distant, ping vers l’autre site, ping vers le DNS, et ping refusé vers l’autre client.'))])}
<p>{t('No change is needed on the P routers or the route reflector.', 'Aucun changement n’est nécessaire sur les P ni sur le route reflector.')}</p>""")

    X["lessons"] = (t("Lessons learned", "Retours d’expérience"), f"""
<h2>{t('Lessons learned', 'Retours d’expérience')}</h2>
{table([t('Lesson', 'Leçon'), t('Detail', 'Détail')],
       [[t('Extranets and overlapping addresses do not mix by themselves', 'Extranet et adresses qui se chevauchent ne vont pas ensemble seuls'), t('Plan NAT or unique service-facing prefixes before writing RT policy', 'Prévoir du NAT ou des préfixes uniques côté services avant d’écrire la politique RT')],
        [t('Order matters on IOS', 'L’ordre compte sur IOS'), t('<code>vrf forwarding</code> wipes the interface IP: apply it first', '<code>vrf forwarding</code> efface l’IP de l’interface : l’appliquer en premier')],
        [t('Check the LSP before blaming BGP', 'Vérifier le LSP avant d’accuser BGP'), t('Most "VPN down" cases were a missing label, not a missing route', 'La plupart des « VPN en panne » venaient d’un label manquant, pas d’une route manquante')],
        [t('One route reflector is a lab shortcut', 'Un seul route reflector est un raccourci de lab'), t('Production needs two RRs on different P routers, same cluster-id', 'La production demande deux RR sur des P différents, même cluster-id')]])}""")

    ORDER = ["overview", "scope", "requirements", "architecture", "addressing", "design", "controlplane", "dataplane", "rtpolicy", "pece", "core",
             "config", "extranetcfg", "cesec", "qos", "validation", "outputs", "failures", "troubleshooting", "addsite", "lessons", "takeaways"]
    sections = [
        ("overview", t("Context", "Contexte"), f"""
<h2>{t('Context &amp; objectives', 'Contexte &amp; objectifs')}</h2>
{note(t('Lab and design project built in EVE-NG on Cisco IOS images. ASNs, prefixes and loopbacks are lab values. It complements the SD-WAN case study: many enterprises still run MPLS VPNs, alone or next to internet-based SD-WAN.',
        'Projet de lab et de conception réalisé sous EVE-NG avec des images Cisco IOS. ASN, préfixes et loopbacks sont des valeurs de lab. Il complète l’étude SD-WAN : beaucoup d’entreprises exploitent encore des VPN MPLS, seuls ou à côté d’un SD-WAN sur internet.'))}
<p>{t('The goal was to build, end to end, what an operator delivers when a company buys an <strong>MPLS L3VPN</strong>: private routing between sites over a shared core, with customers strictly isolated from each other, and one controlled exception for shared services.',
      'L’objectif : construire de bout en bout ce qu’un opérateur livre quand une entreprise achète un <strong>VPN MPLS L3</strong> : un routage privé entre sites sur un cœur partagé, des clients strictement isolés les uns des autres, et une exception maîtrisée pour les services partagés.')}</p>
{bullets([t('A core that knows nothing about customers: P routers only switch labels.', 'Un cœur qui ignore tout des clients : les P ne font que commuter des labels.'),
          t('Two customers with <strong>overlapping addressing</strong> (both use 192.168.10.0/24), kept apart by VRFs and route distinguishers.', 'Deux clients avec un <strong>adressage qui se chevauche</strong> (tous deux en 192.168.10.0/24), séparés par les VRF et les route distinguishers.'),
          t('MP-BGP VPNv4 through a route reflector, so adding a PE means one BGP session, not a full mesh.', 'MP-BGP VPNv4 via un route reflector : ajouter un PE = une session BGP, pas un full mesh.'),
          t('A shared-services VRF (DNS, monitoring) reachable by both customers, without the customers reaching each other.', 'Une VRF de services partagés (DNS, supervision) joignable par les deux clients, sans que les clients se voient entre eux.')])}"""),
        ("architecture", "Architecture", f"""
<h2>Architecture</h2>
{topo}
{table([t('Layer', 'Couche'), t('Protocol', 'Protocole'), t('Role', 'Rôle')],
       [[t('Core IGP', 'IGP du cœur'), 'OSPF area 0', t('Reachability between PE/P/RR loopbacks (/32)', 'Joignabilité entre les loopbacks PE/P/RR (/32)')],
        [t('Label distribution', 'Distribution des labels'), 'LDP', t('A label-switched path to every PE loopback', 'Un LSP vers chaque loopback de PE')],
        [t('VPN routes', 'Routes VPN'), 'MP-BGP VPNv4', t('Customer prefixes + RD + route targets + VPN label', 'Préfixes clients + RD + route-targets + label VPN')],
        [t('Customer edge', 'Bord client'), 'eBGP PE–CE', t('Each CE advertises its LAN into its VRF', 'Chaque CE annonce son LAN dans sa VRF')]])}
{table(['VRF', 'RD', t('Export RT', 'RT export'), t('Import RT', 'RT import')],
       [['CUST-A', '65000:101', '65000:101 (+ 65000:901 ' + t('on its NAT pool only', 'sur son pool NAT uniquement') + ')', '65000:101, 65000:900'],
        ['CUST-B', '65000:201', '65000:201 (+ 65000:901 ' + t('on its NAT pool only', 'sur son pool NAT uniquement') + ')', '65000:201, 65000:900'],
        ['SHARED', '65000:900', '65000:900', '65000:901']])}"""),
        ("design", t("Design choices", "Choix de conception"), f"""
<h2>{t('Design choices', 'Choix de conception')}</h2>
{dcards([(t('why a route reflector', 'pourquoi un route reflector'), t('No iBGP full mesh', 'Pas de full mesh iBGP'), t('With n PEs a full mesh needs n(n−1)/2 sessions. The RR keeps it at one session per PE and stays out of the forwarding path.', 'Avec n PE, un full mesh demande n(n−1)/2 sessions. Le RR ramène cela à une session par PE et reste hors du chemin de données.')),
          (t('why RD ≠ RT', 'pourquoi RD ≠ RT'), t('Uniqueness vs. policy', 'Unicité vs politique'), t('The RD only makes overlapping prefixes unique in BGP. Route targets decide which VRF imports what: that is where the security policy lives.', 'Le RD rend seulement uniques des préfixes qui se chevauchent dans BGP. Ce sont les route-targets qui décident quelle VRF importe quoi : c’est là que vit la politique de sécurité.')),
          (t('why a shared-services RT', 'pourquoi un RT de services partagés'), t('Hub-and-spoke extranet', 'Extranet en étoile'), t('Customers import 65000:900 but never each other’s RT. Shared services import only 65000:901, which is attached to each customer’s unique NAT pool. A and B reach DNS, never each other, and their overlapping LANs never meet.', 'Les clients importent 65000:900 mais jamais le RT de l’autre. Les services partagés n’importent que 65000:901, posé sur le pool NAT unique de chaque client. A et B joignent le DNS, jamais l’un l’autre, et leurs LAN qui se chevauchent ne se croisent jamais.')),
          (t('why /32 loopbacks', 'pourquoi des loopbacks en /32'), t('Labels follow the BGP next hop', 'Les labels suivent le next hop BGP'), t('LDP binds labels to IGP prefixes. If the PE loopback is advertised as anything but a /32, the LSP can break and VPN traffic is dropped.', 'LDP associe des labels aux préfixes de l’IGP. Si la loopback du PE n’est pas annoncée en /32, le LSP peut casser et le trafic VPN est perdu.'))])}"""),
        ("config", t("Configuration", "Configuration"), f"""
<h2>{t('Key configuration', 'Configuration clé')}</h2>
{code('PE1 · core: OSPF + LDP', """
router ospf 1
 router-id 10.0.0.1
 network 10.0.0.1 0.0.0.0 area 0
 network 10.1.0.0 0.0.255.255 area 0
!
mpls label protocol ldp
mpls ldp router-id Loopback0 force
!
interface GigabitEthernet0/1
 description to-P1
 ip address 10.1.11.1 255.255.255.252
 mpls ip
""")}
{code('PE1 · VRFs and route targets', """
vrf definition CUST-A
 rd 65000:101
 address-family ipv4
  route-target export 65000:101
  route-target import 65000:101
  route-target import 65000:900
!
vrf definition CUST-B
 rd 65000:201
 address-family ipv4
  route-target export 65000:201
  route-target import 65000:201
  route-target import 65000:900
!
interface GigabitEthernet0/2
 description to-CE-A1
 vrf forwarding CUST-A
 ip address 172.16.11.1 255.255.255.252
""")}
{code('PE1 · MP-BGP to the RR and eBGP to the CEs', """
router bgp 65000
 bgp router-id 10.0.0.1
 no bgp default ipv4-unicast
 neighbor 10.0.0.10 remote-as 65000
 neighbor 10.0.0.10 update-source Loopback0
 !
 address-family vpnv4
  neighbor 10.0.0.10 activate
  neighbor 10.0.0.10 send-community extended
 exit-address-family
 !
 address-family ipv4 vrf CUST-A
  neighbor 172.16.11.2 remote-as 65101
  neighbor 172.16.11.2 activate
 exit-address-family
""")}
{code('RR · route reflector for VPNv4', """
router bgp 65000
 bgp router-id 10.0.0.10
 no bgp default ipv4-unicast
 neighbor PE peer-group
 neighbor PE remote-as 65000
 neighbor PE update-source Loopback0
 neighbor 10.0.0.1 peer-group PE
 neighbor 10.0.0.2 peer-group PE
 !
 address-family vpnv4
  neighbor PE send-community extended
  neighbor PE route-reflector-client
  neighbor 10.0.0.1 activate
  neighbor 10.0.0.2 activate
 exit-address-family
""")}"""),
        ("validation", t("Validation", "Validation"), f"""
<h2>{t('Validation test plan', 'Plan de tests')}</h2>
{table([t('Test', 'Test'), t('Command', 'Commande'), t('Expected result', 'Résultat attendu')],
       [[t('Core labels', 'Labels du cœur'), '<code>show mpls ldp neighbor</code>', t('LDP Oper on every core link', 'LDP Oper sur chaque lien du cœur')],
        [t('LSP to remote PE', 'LSP vers le PE distant'), '<code>show mpls forwarding-table 10.0.0.2</code>', t('Outgoing label present', 'Label sortant présent')],
        [t('VPNv4 sessions', 'Sessions VPNv4'), '<code>show bgp vpnv4 unicast all summary</code>', t('Both PEs Established with the RR', 'Les deux PE en Established avec le RR')],
        [t('Customer routes', 'Routes clients'), '<code>show ip route vrf CUST-A</code>', t('Remote CUST-A LAN + shared services, no CUST-B', 'LAN CUST-A distant + services partagés, aucun CUST-B')],
        [t('Isolation', 'Isolation'), t('Ping CE-A1 → CE-B2', 'Ping CE-A1 → CE-B2'), t('Fails, by design', 'Échoue, par conception')],
        [t('Shared services', 'Services partagés'), t('Ping CE-A1 and CE-B1 → CE-SH', 'Ping CE-A1 et CE-B1 → CE-SH'), t('Both succeed', 'Les deux réussissent')],
        [t('Core is customer-blind', 'Cœur aveugle aux clients'), t('<code>show ip route</code> on P1', '<code>show ip route</code> sur P1'), t('Only core loopbacks and links', 'Uniquement loopbacks et liens du cœur')]])}"""),
        ("troubleshooting", t("Troubleshooting", "Dépannage"), f"""
<h2>{t('Failures I reproduced and fixed', 'Pannes reproduites et corrigées')}</h2>
{table([t('Symptom', 'Symptôme'), t('Root cause', 'Cause'), t('Fix', 'Correction')],
       [[t('VPNv4 routes received but not in the VRF', 'Routes VPNv4 reçues mais absentes de la VRF'), t('Import RT missing or mistyped', 'RT d’import absent ou mal saisi'), t('Align export/import RTs; check <code>show bgp vpnv4 unicast all</code>', 'Aligner export/import ; vérifier <code>show bgp vpnv4 unicast all</code>')],
        [t('Routes in the VRF, traffic black-holed', 'Routes dans la VRF, trafic perdu'), t('No LSP to the BGP next hop (LDP down on one link)', 'Pas de LSP vers le next hop BGP (LDP tombé sur un lien)'), t('Restore <code>mpls ip</code>; check labels with <code>traceroute vrf</code>', 'Rétablir <code>mpls ip</code> ; vérifier les labels avec <code>traceroute vrf</code>')],
        [t('RR reflects nothing', 'Le RR ne réfléchit rien'), t('Extended communities not sent', 'Communautés étendues non envoyées'), t('<code>send-community extended</code> on every VPNv4 neighbor', '<code>send-community extended</code> sur chaque voisin VPNv4')],
        [t('Large packets fail, pings work', 'Gros paquets en échec, pings OK'), t('Two labels add 8 bytes over a 1500 MTU core', 'Deux labels ajoutent 8 octets sur un cœur à MTU 1500'), t('Raise core MTU (<code>mpls mtu</code>) or clamp MSS at the edge', 'Augmenter la MTU du cœur (<code>mpls mtu</code>) ou ajuster le MSS en bordure')]])}"""),
        ("takeaways", t("Takeaways", "À retenir"), f"""
<h2>{t('MPLS vs. SD-WAN: how I would advise a client', 'MPLS ou SD-WAN : ce que je conseillerais à un client')}</h2>
{bullets([t('MPLS L3VPN gives predictable latency and an operator SLA, at a higher cost per site.', 'Le VPN MPLS L3 offre une latence prévisible et une SLA opérateur, pour un coût par site plus élevé.'),
          t('Internet-based SD-WAN gives two cheaper links per site and application-aware steering, but relies on your own probes and security.', 'Le SD-WAN sur internet donne deux liens moins chers par site et un pilotage par application, mais repose sur vos propres sondes et votre sécurité.'),
          t('A common middle ground: keep MPLS as one SD-WAN member for critical sites and add internet as the second, then decide per site after a few months of SLA data.', 'Un compromis fréquent : garder le MPLS comme un membre SD-WAN sur les sites critiques et ajouter internet en second, puis décider site par site après quelques mois de mesures SLA.')])}
<p>{t('Want to build it yourself? The step-by-step version is in the <a href="../labs/mpls-vrf.html">MPLS L3VPN &amp; VRF lab guide</a>.', 'Envie de le monter vous-même ? La version pas à pas est dans le <a href="../labs/mpls-vrf.html">guide de lab MPLS L3VPN &amp; VRF</a>.')}</p>"""),
    ]
    have = {sid: (sid, lbl, html) for sid, lbl, html in sections}
    for k, (lbl, html) in X.items():
        have[k] = (k, lbl, html)
    return [have[k] for k in ORDER if k in have]


BUILDERS = {"sdwan": sdwan, "mpls-l3vpn": mpls, "hybrid-cloud": hybrid, "lan-optimization": lan, "monitoring-stack": monitoring}

META = {
    "mpls-l3vpn": dict(kpis=[("2", ("isolated customer VRFs", "VRF clients isolées")), ("1", ("route reflector", "route reflector")), ("3", ("RT policies", "politiques RT")), ("0", ("customer routes in the core", "route client dans le cœur"))],
                       metas=[(("Type", "Type"), ("Lab + design", "Lab + conception")), (("Stack", "Stack"), ("Cisco IOS · OSPF · LDP · MP-BGP VPNv4", "Cisco IOS · OSPF · LDP · MP-BGP VPNv4")), (("Validation", "Validation"), ("EVE-NG", "EVE-NG"))]),
    "sdwan": dict(kpis=[("4", ("sites", "sites")), (("≈1.5 s", "≈1,5 s"), ("lab failover", "bascule en lab")), ("3–5 min", ("before (static routes)", "avant (routes statiques)")), (("90 d", "90 j"), ("log retention", "rétention des logs"))],
                  metas=[(("Role", "Rôle"), ("Network security project lead", "Chef de projet sécurité réseau")), (("Stack", "Stack"), ("FortiGate 7.4 · FortiManager · FortiAnalyzer", "FortiGate 7.4 · FortiManager · FortiAnalyzer")), (("Validation", "Validation"), ("EVE-NG", "EVE-NG"))]),
    "hybrid-cloud": dict(kpis=[("2", ("clouds", "clouds")), ("3", ("BGP peers", "pairs BGP")), ("IKEv2", ("route-based IPsec", "IPsec route-based")), ("1", ("monitoring view", "vue de supervision"))],
                         metas=[(("Type", "Type"), ("Lab project", "Projet de lab")), (("Stack", "Stack"), ("FortiGate · Azure VPN GW · AWS TGW · PRTG", "FortiGate · Azure VPN GW · AWS TGW · PRTG"))]),
    "lan-optimization": dict(kpis=[("3", ("tiers", "couches")), ("12", ("user VLANs (4 roles × 3 buildings)", "VLAN utilisateurs (4 rôles × 3 bâtiments)")), ("800+", ("hosts in the old /16", "hôtes dans l’ancien /16")), ("&lt;1 s", ("HSRP switchover (lab)", "bascule HSRP (lab)"))],
                             metas=[(("Type", "Type"), ("Design + EVE-NG lab", "Conception + lab EVE-NG")), (("Stack", "Stack"), ("Cisco Catalyst · OSPF · HSRP · PRTG", "Cisco Catalyst · OSPF · HSRP · PRTG"))]),
    "monitoring-stack": dict(kpis=[("SNMPv3", ("authPriv everywhere", "authPriv partout")), ("5", ("severity levels", "niveaux de sévérité")), ("auto", ("ticket open &amp; close", "ouverture &amp; clôture des tickets")), ("1", ("NOC view", "vue NOC"))],
                             metas=[(("Type", "Type"), ("Operations", "Exploitation")), (("Stack", "Stack"), ("Zabbix · PRTG · GLPI", "Zabbix · PRTG · GLPI"))]),
}

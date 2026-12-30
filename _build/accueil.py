"""Homepage (FR + EN): one light page in plain words. Styles: assets/css/accueil.css, script: assets/js/accueil.js.
Edit the texts here with t('English', 'Français'), then run build.py."""
from cadre import entete, pied
from common import VER, L, EMAIL, LINKEDIN, SITE, FAVICON, esc


def accueil(lang):
    x = L(lang); t = x.t
    root = "../" if lang == "fr" else ""
    cv = root + t("assets/CV_Tarek_MEDJOUB_EN.pdf", "assets/CV_Tarek_MEDJOUB.pdf")
    other = t("fr/index.html", "../index.html")
    canon = SITE + t("index.html", "fr/index.html")
    title = t("Tarek Medjoub | Network & Security Engineer in Paris", "Tarek Medjoub | Ingénieur Réseaux & Sécurité à Paris")
    desc = t("Freelance network and security engineer in Paris: Fortinet SD-WAN, firewalls, MPLS VPN, BGP/OSPF, IPsec and Azure/AWS connectivity.",
             "Ingénieur réseaux et sécurité freelance à Paris : SD-WAN Fortinet, pare-feu, VPN MPLS, BGP/OSPF, IPsec et connexion à Azure et AWS.")
    jsonld = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Tarek Medjoub","jobTitle":"%s",
"email":"mailto:%s","url":"%s","address":{"@type":"PostalAddress","addressLocality":"Paris","addressCountry":"FR"},
"sameAs":["%s"],"knowsLanguage":["fr","en"],
"knowsAbout":["Fortinet SD-WAN","MPLS L3VPN","FortiGate","BGP","OSPF","IPsec VPN","Azure VPN Gateway","AWS Transit Gateway","Zabbix","PRTG","Network security"]}
</script>""" % (t("Network & Security Engineer", "Ingénieur Réseaux & Sécurité"), EMAIL, SITE, LINKEDIN)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Tarek Medjoub">
<meta name="theme-color" content="#0a3fd4">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}index.html">
<link rel="alternate" hreflang="fr" href="{SITE}fr/index.html">
<link rel="alternate" hreflang="x-default" href="{SITE}index.html">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t('en_GB', 'fr_FR')}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}assets/img/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}assets/img/og-image.png">
<link rel="icon" type="image/svg+xml" href="{root}{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600;14..32,700;14..32,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/site.css?v={VER}">
<link rel="stylesheet" href="{root}assets/css/accueil.css?v={VER}">
{jsonld}
</head>
<body>
<a class="skip" href="#top">{t('Skip to content', 'Aller au contenu')}</a>
{entete(x, "", other, home=True)}

<main id="top">
<section class="hero"><div class="gl" aria-hidden="true"><div class="w"><i></i><i></i><i></i></div></div><div class="w">
  <span class="av">{t('Available for freelance assignments in France', 'Disponible pour des missions freelance en France')}</span>
  <h1>Tarek Medjoub</h1>
  <div class="hr"><div><h2>{t('I keep your company’s network running.', 'Je fais en sorte que le réseau de votre entreprise ne s’arrête pas.')}</h2><p>{t('Network and security engineer in Paris. I connect your sites, protect them and plan for the day a connection goes down.', 'Ingénieur réseaux et sécurité à Paris. Je relie vos sites, je les protège et je prévois ce qui se passe quand une connexion tombe.')}</p><div class="bt"><a class="pill" href="contact.html">{t('Discuss your project', 'Parler de votre projet')}</a><a class="pill o" href="{cv}" download>{t('Download my CV', 'Télécharger mon CV')}</a></div></div>
  <div class="card"><h3>{t('A site loses its connection. How long is it offline?', 'La connexion d’un site tombe. Combien de temps est-il coupé ?')}</h3>
    <div class="br"><span>{t('Before', 'Avant')}</span><b>{t('3 to 5 minutes', '3 à 5 minutes')}</b><div><i></i></div></div>
    <div class="br gd"><span>{t('After', 'Après')}</span><b>{t('1.5 seconds', '1,5 seconde')}</b><div><i></i></div></div>
    <small>{t('Project run in a company. The 1.5 seconds were measured in the lab, before going live.', 'Projet mené en entreprise. Les 1,5 seconde ont été mesurées en laboratoire, avant la mise en service.')}</small></div></div>
</div></section>

<section id="services"><div class="w"><h2 class="tt">{t('What I can do for you', 'Ce que je peux faire pour vous')}</h2>
<div class="bn">
  <a class="t t1" href="services.html"><svg viewBox="60 0 680 240" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-width="16"><path d="M150 130C260 10 540 10 650 130" stroke="#ff6f61" stroke-dasharray="1 30"/><path d="M150 130C260 250 540 250 650 130" stroke="#1fc98b"/><path class="mv" d="M150 130C260 250 540 250 650 130" stroke="#fff" stroke-width="7" stroke-dasharray="1 59"/></g><rect x="82" y="78" width="112" height="104" rx="24" fill="#2f7bff"/><path d="M112 158v-46l26-18 26 18v46z" fill="#fff"/><rect x="606" y="78" width="112" height="104" rx="24" fill="#2f7bff"/><path d="M636 158V98h52v60z" fill="#fff"/><path d="M650 112h8M666 112h8M650 128h8M666 128h8" stroke="#2f7bff" stroke-width="7"/></svg><h3>{t('Prevent outages', 'Éviter les coupures')}</h3><p>{t('Each site has two connections. If the first one fails, the second takes over on its own.', 'Chaque site a deux connexions. Si la première tombe, la deuxième prend le relais toute seule.')}</p></a>
  <a class="t t2" href="services.html"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><path d="M200 34l82 30v62c0 52-36 84-82 100-46-16-82-48-82-100V64z" fill="#0a3fd4"/><path d="M164 130l27 27 50-56" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg><h3>{t('Protect your network', 'Protéger votre réseau')}</h3><p>{t('I review your firewall and close what does not need to be open.', 'Je revois votre pare-feu et je ferme ce qui n’a pas besoin d’être ouvert.')}</p></a>
  <a class="t t3" href="services.html"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><g fill="none" stroke="#1558e8" stroke-width="12" stroke-linecap="round"><path d="M200 120L92 196M200 120l108 76M200 120v92"/></g><path d="M146 146a42 42 0 0 1 2-84 58 58 0 0 1 108-6 45 45 0 0 1 2 90z" fill="#0a3fd4"/><g fill="#fff" stroke="#1558e8" stroke-width="9"><circle cx="86" cy="200" r="20"/><circle cx="200" cy="212" r="20"/><circle cx="314" cy="200" r="20"/></g></svg><h3>{t('Connect your sites and the cloud', 'Relier vos sites et le cloud')}</h3><p>{t('Your offices, Azure and AWS communicate securely.', 'Vos bureaux, Azure et AWS communiquent en toute sécurité.')}</p></a>
  <a class="t t4" href="services.html"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><path d="M60 176h64l26-62 38 96 40-150 30 116h82" fill="none" stroke="#0a7a53" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><circle cx="228" cy="60" r="21" fill="#ff6f61"/></svg><h3>{t('Spot problems before your teams do', 'Voir le problème avant vos équipes')}</h3><p>{t('An alert goes out as soon as a device struggles, and a ticket opens.', 'Une alerte part dès qu’un équipement faiblit, et un ticket s’ouvre.')}</p></a>
  <a class="t t5" href="services.html"><svg viewBox="0 0 400 240" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><rect x="112" y="36" width="176" height="196" rx="22" fill="#fff"/><g stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M196 84h62M196 134h62M196 184h40" stroke="#b9cffb"/><path d="M140 84l9 9 17-20M140 134l9 9 17-20" stroke="#1fc98b"/><path d="M143 174l20 20M163 174l-20 20" stroke="#ff6f61"/></g></svg><h3>{t('Know what to fix first', 'Savoir quoi corriger d’abord')}</h3><p>{t('A clear audit, with priorities in order.', 'Un audit clair, avec les priorités dans l’ordre.')}</p></a>
</div></div></section>

<section id="featured"><div class="w ph"><h2 class="tt">{t('What I have done', 'Ce que j’ai déjà fait')}</h2><div class="nx"><button id="pv" aria-label="{t('Previous projects', 'Projets précédents')}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button><button id="nt" aria-label="{t('Next projects', 'Projets suivants')}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button></div></div>
<div class="rail" id="rail" tabindex="0" aria-label="{t('Projects, scrollable', 'Projets, à faire défiler')}">
  <a class="pj" href="projects/sdwan.html"><div class="v" style="background:#0a3fd4"><svg viewBox="0 0 560 330" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke-width="13" stroke-linecap="round"><path d="M110 80L280 165M110 250L280 165M450 80L280 165M450 250L280 165" stroke="#8fd8ff"/><path class="mv" d="M110 80L280 165M110 250L280 165M450 80L280 165M450 250L280 165" stroke="#fff" stroke-width="6" stroke-dasharray="1 39"/></g><circle cx="280" cy="165" r="54" fill="#fff"/><path d="M256 190v-42l24-17 24 17v42z" fill="#0a3fd4"/><g fill="#2f7bff" stroke="#fff" stroke-width="8"><circle cx="106" cy="78" r="32"/><circle cx="106" cy="252" r="32"/><circle cx="454" cy="78" r="32"/><circle cx="454" cy="252" r="32"/></g></svg></div><h3>{t('Sites that stay connected', 'Des sites qui restent connectés')}</h3><p>{t('I led the move of a multisite industrial network to a system that switches connections on its own.', 'J’ai piloté le passage d’un réseau industriel de plusieurs sites à un système qui change de connexion tout seul.')}</p><span>{t('Company project, Condor Electronics', 'Projet en entreprise, Condor Electronics')}</span></a>
  <a class="pj" href="projects/monitoring-stack.html"><div class="v" style="background:#c9f5e2"><svg viewBox="0 0 560 330" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g transform="rotate(-5 280 165)"><rect x="110" y="54" width="340" height="66" rx="20" fill="#fff"/><rect x="110" y="134" width="340" height="66" rx="20" fill="#fff"/><rect x="110" y="214" width="340" height="66" rx="20" fill="#0a7a53"/><circle cx="148" cy="87" r="13" fill="#ff6f61"/><circle cx="148" cy="167" r="13" fill="#ffb800"/><path d="M138 247l8 8 14-16" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><g stroke="#bfe5d6" stroke-width="13" stroke-linecap="round"><path d="M186 87h190M186 167h140"/><path d="M186 247h170" stroke="#5fc3a0"/></g></g></svg></div><h3>{t('No more forgotten alerts', 'Plus aucune alerte oubliée')}</h3><p>{t('Alerts arrived by email and nobody followed them up. Each one now becomes a ticket.', 'Les alertes arrivaient par e-mail et personne ne les suivait. Chacune devient maintenant un ticket.')}</p><span>{t('Operations, Condor Electronics', 'Exploitation, Condor Electronics')}</span></a>
  <a class="pj" href="projects/hybrid-cloud.html"><div class="v" style="background:#8fd8ff"><svg viewBox="0 0 560 330" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke-width="13" stroke-linecap="round" stroke="#0a3fd4"><path d="M280 260C280 180 160 200 160 130M280 260C280 180 400 200 400 130"/></g><path d="M112 142a36 36 0 0 1 2-72 50 50 0 0 1 93-5 38 38 0 0 1 2 77z" fill="#fff"/><path d="M352 142a36 36 0 0 1 2-72 50 50 0 0 1 93-5 38 38 0 0 1 2 77z" fill="#fff"/><rect x="228" y="226" width="104" height="80" rx="20" fill="#0a3fd4"/><path d="M256 286v-32l24-15 24 15v32z" fill="#fff"/></svg></div><h3>{t('One office connected to two clouds', 'Un bureau relié à deux clouds')}</h3><p>{t('The same site reaches Azure and AWS, and the two clouds stay separate.', 'Le même site communique avec Azure et AWS, sans que les deux clouds se mélangent.')}</p><span>{t('Built in the lab', 'Réalisé en laboratoire')}</span></a>
  <a class="pj" href="projects/mpls-l3vpn.html"><div class="v" style="background:#0a1c4a"><svg viewBox="0 0 560 330" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect x="60" y="115" width="440" height="100" rx="50" fill="#1b3576"/><g fill="none" stroke-width="15" stroke-linecap="round"><path d="M100 148H460" stroke="#8fd8ff"/><path d="M100 182H460" stroke="#1fc98b"/><path class="mv" d="M100 148H460M460 182H100" stroke="#fff" stroke-width="6" stroke-dasharray="1 59"/></g><g fill="#8fd8ff"><circle cx="76" cy="70" r="28"/><circle cx="484" cy="70" r="28"/></g><g fill="#1fc98b"><circle cx="76" cy="260" r="28"/><circle cx="484" cy="260" r="28"/></g></svg></div><h3>{t('Two clients, one network, fully separate', 'Deux clients, un réseau, zéro mélange')}</h3><p>{t('Two companies share the same infrastructure without ever seeing each other.', 'Deux entreprises partagent la même infrastructure sans jamais se voir.')}</p><span>{t('Designed and tested in the lab', 'Conçu et testé en laboratoire')}</span></a>
  <a class="pj" href="projects/lan-optimization.html"><div class="v" style="background:#e3edff"><svg viewBox="0 0 560 330" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g><rect x="96" y="52" width="112" height="104" rx="22" fill="#0a3fd4"/><rect x="224" y="52" width="112" height="104" rx="22" fill="#2f7bff"/><rect x="352" y="52" width="112" height="104" rx="22" fill="#8fd8ff"/><rect x="96" y="172" width="112" height="104" rx="22" fill="#8fd8ff"/><rect x="224" y="172" width="112" height="104" rx="22" fill="#0a1c4a"/><rect x="352" y="172" width="112" height="104" rx="22" fill="#1fc98b"/></g><g fill="#fff"><circle cx="152" cy="104" r="15"/><circle cx="280" cy="104" r="15"/><circle cx="408" cy="104" r="15"/><circle cx="152" cy="224" r="15"/><circle cx="280" cy="224" r="15"/><circle cx="408" cy="224" r="15"/></g></svg></div><h3>{t('A large network put back in order', 'Un grand réseau remis en ordre')}</h3><p>{t('Over 800 mixed devices, split into 12 separate zones by role.', 'Plus de 800 appareils mélangés, répartis en 12 zones séparées selon leur rôle.')}</p><span>{t('Design, validated in the lab', 'Conception, validée en laboratoire')}</span></a>
</div></section>

<section id="experience"><div class="w"><h2 class="tt">{t('My experience', 'Mon parcours')}</h2>
<div class="pa"><div><time>{t('Oct 2023 to Sep 2025', 'Oct. 2023 à sept. 2025')}</time><h3>{t('Team leader', 'Chef d’équipe')}</h3><p>{t('Condor Electronics. Six people, four technicians and two engineers, on a multisite industrial network.', 'Condor Electronics. Six personnes, quatre techniciens et deux ingénieurs, sur un réseau industriel de plusieurs sites.')}</p></div><div><time>{t('Mar to Sep 2026', 'Mars à sept. 2026')}</time><h3>{t('Assistant project manager', 'Assistant chef de projet')}</h3><p>{t('SGHP, internship. Supporting a migration to the cloud.', 'SGHP, en stage. Accompagnement d’une migration vers le cloud.')}</p></div><div><time>{t('Since Aug 2026', 'Depuis août 2026')}</time><h3>{t('Independent', 'Indépendant')}</h3><p>{t('98K Solutions. Audits, security and site connectivity, on assignment in France.', '98K Solutions. Audits, sécurité et connexion de sites, en mission en France.')}</p></div></div>
<div class="dp"><div><b>{t('Degrees', 'Diplômes')}</b><p>{t('MBA in Management and Project Management. Master’s in Networks and Telecommunications.', 'MBA Management et Gestion de projet. Master Réseaux et Télécommunications.')}</p></div><div><b>Certifications</b><p>{t('Aviatrix Multicloud, Huawei HCIA Cloud and Routing. CCNP and Fortinet in progress.', 'Aviatrix Multicloud, Huawei HCIA Cloud et Routing. CCNP et Fortinet en préparation.')}</p></div><a class="pill" href="{cv}" download>{t('Download my CV', 'Télécharger mon CV')}</a></div>
</div></section>

</main>
{pied(x, root, "", home=True)}
<script src="{root}assets/js/accueil.js?v={VER}" defer></script>
</body>
</html>
"""

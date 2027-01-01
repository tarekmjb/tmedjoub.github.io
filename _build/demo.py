"""demo.html: the same video call on two networks. The visitor cuts the connection and sees which call survives.
Styles: assets/css/demo.css. Behaviour: assets/js/demo.js. Texts: t('English', 'Français').
Figures: 1.5 s is the lab measurement, 3 to 5 minutes is the former setup (see projects/sdwan.html)."""
import json
from common import L, VER, layout, root_of

PERSON = """<svg class="who" viewBox="0 0 560 340" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
<g class="pic"><rect width="560" height="340" fill="#d3f0ff"/><path d="M40 340v-96a46 46 0 0 1 92 0v96z" fill="#8fd8ff"/>
<path d="M430 92h96M430 168h96" stroke="#8fd8ff" stroke-width="10" stroke-linecap="round"/><path d="M442 86V48h15v38zM461 86V38h17v48zM482 86V54h13v32z" fill="#1558e8"/><path d="M452 162v-26h34v26z" fill="#ff6f61"/><path d="M469 136c-22-8-22-30-16-36 10 4 16 16 16 36zm0 0c20-6 24-26 18-34-12 4-18 16-18 34z" fill="#1fc98b"/>
<g class="bodyy"><path d="M138 340c0-76 58-106 142-106s142 30 142 106z" fill="#1558e8"/><path d="M243 206h74v36c0 20-16 32-37 32s-37-12-37-32z" fill="#c98560"/><path d="M232 240l48 40 48-40 14 8-38 52-24-20-24 20-38-52z" fill="#fff"/>
<g class="head"><path d="M194 146c-10-70 34-108 88-108s96 36 84 108l-10 26H204z" fill="#0a1c4a"/><ellipse cx="206" cy="162" rx="13" ry="18" fill="#c98560"/><ellipse cx="354" cy="162" rx="13" ry="18" fill="#c98560"/><path d="M210 128c0-22 22-34 70-34s70 12 70 34v42c0 42-32 68-70 68s-70-26-70-68z" fill="#e0a07a"/><path d="M204 136c-2-40 30-60 76-60s80 20 76 60c-36 2-64-8-82-24-16 16-40 24-70 24z" fill="#0a1c4a"/>
<path d="M235 149q13-10 26-3M299 146q13-7 26 3" fill="none" stroke="#0a1c4a" stroke-width="6" stroke-linecap="round"/><g class="eyes" fill="#0a1c4a"><circle cx="248" cy="164" r="7"/><circle cx="312" cy="164" r="7"/></g><path d="M281 168l-6 22h11" fill="none" stroke="#c98560" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path class="mouth" d="M256 202q24 7 48 0c0 18-10 27-24 27s-24-9-24-27z" fill="#7c2f2b"/></g></g></g></svg>"""

LINKS = """<svg class="lks" viewBox="0 0 560 130" aria-hidden="true"><g fill="none" stroke-linecap="round">
<path class="l1" d="M84 58C170 14 390 14 476 58"/><path class="l2" d="M84 76C170 122 390 122 476 76"/><path class="f1" d="M84 58C170 14 390 14 476 58"/><path class="f2" d="M84 76C170 122 390 122 476 76"/></g>
<g class="snip"><circle cx="280" cy="25" r="20" fill="#fff"/><path d="M272 17l16 16M288 17l-16 16" stroke="#ff6f61" stroke-width="6" stroke-linecap="round"/></g>
<rect x="26" y="32" width="70" height="70" rx="20" fill="#fff"/><path d="M43 86V62l18-14 18 14v24z" fill="#0a3fd4"/><rect x="464" y="32" width="70" height="70" rx="20" fill="#fff"/><path d="M482 88V46h34v42z" fill="#0a3fd4"/><path d="M491 56h5M502 56h5M491 68h5M502 68h5" stroke="#fff" stroke-width="5"/></svg>"""


def demo_page(lang):
    x = L(lang)
    t = x.t
    root = root_of(lang, "demo.html")

    def call(key, name, sub):
        return f"""<article class="call" id="call{key}" data-s="ok">
      <div class="hd"><div><h2>{name}</h2><p class="sub">{sub}</p></div>
      <p class="ck"><strong class="clk">0 s</strong><span class="why">{t('of interruption', 'de coupure')}</span></p></div>
      <div class="scr">{PERSON}<span class="st">{t('Call in progress', 'Appel en cours')}</span><span class="spin"></span><p class="cap" aria-hidden="true"></p></div>
      {LINKS}
    </article>"""

    steps = [("0 s", t("The connection drops", "La connexion tombe"), t("Nobody has called for help yet.", "Personne n’a encore appelé le support.")),
             (t("0.5 s", "0,5 s"), t("First test fails", "Premier test sans réponse"), t("The firewall tests each connection twice a second.", "Le pare-feu teste chaque connexion deux fois par seconde.")),
             (t("1 s", "1 s"), t("Second test fails", "Deuxième test sans réponse"), t("It waits for one more, to avoid a false alarm.", "Il en attend un dernier, pour éviter une fausse alerte.")),
             (t("1.5 s", "1,5 s"), t("Traffic changes route", "Le trafic change de route"), t("The second provider takes over. The call resumes.", "Le deuxième opérateur prend le relais. L’appel reprend."))]
    tech = [(t("Test", "Sonde"), t("every 500 ms, link declared down after 3 losses", "toutes les 500 ms, lien déclaré mort après 3 pertes")),
            (t("Slow link", "Lien lent"), t("traffic moves when latency exceeds 100 ms or loss exceeds 2%", "bascule si la latence dépasse 100 ms ou les pertes 2 %")),
            (t("Return", "Retour"), t("after 5 good tests, so traffic does not bounce between links", "après 5 tests réussis, pour éviter les allers-retours")),
            (t("Links", "Liaisons"), t("one IPsec tunnel per provider, BGP on each tunnel", "un tunnel IPsec par opérateur, BGP sur chaque tunnel")),
            (t("Equipment", "Équipements"), "FortiGate, FortiManager, FortiAnalyzer")]
    txt = dict(
        ok=t("Call in progress", "Appel en cours"), down=t("Connection lost", "Connexion perdue"), slow=t("Slow connection", "Connexion lente"), back=t("Call resumed", "Appel rétabli"),
        cut0=t("Connection cut. Both calls freeze.", "Connexion coupée. Les deux appels se figent."),
        cut1=t("On the right, the call is already back. On the left, we wait.", "À droite, l’appel a déjà repris. À gauche, on attend."),
        fast=t("Still waiting. Time is sped up.", "On attend toujours. Le temps est accéléré."),
        cut2=t("Same failure. 1.5 seconds instead of 3 to 5 minutes.", "Même panne. 1,5 seconde au lieu de 3 à 5 minutes."),
        slow0=t("The connection slows down. Both calls break up.", "La connexion ralentit. Les deux appels se hachent."),
        slow1=t("On the right, traffic has moved to the other provider.", "À droite, le trafic est passé chez l’autre opérateur."),
        slow2=t("A slow link is not a cut link: on the left, nothing reacts and the call stays bad.", "Un lien lent n’est pas un lien coupé : à gauche, rien ne réagit et l’appel reste mauvais."),
        off=t("of interruption", "de coupure"), manual=t("then someone changes the route", "puis quelqu’un change la route"), auto=t("then it switches on its own", "puis la bascule se fait toute seule"),
        none=t("Still slow", "Reste lent"), noneWhy=t("the old network only detects full cuts", "l’ancien réseau ne voit que les coupures"), sw=t("Switched", "Basculé"), swWhy=t("to the other provider, on its own", "vers l’autre opérateur, tout seul"),
        long=t("3 to 5 min", "3 à 5 min"), zero="0 s", dec=t(".", ","), fin=t("1.5 s", "1,5 s"),
        say=[t("Good morning everyone.", "Bonjour à tous."), t("The truck leaves at 2 pm.", "Le camion part à 14 h."), t("Do we confirm the order?", "On confirme la commande ?"), t("Great, it’s confirmed.", "Parfait, c’est validé.")],
        sayB=t("… so, do we confirm the order?", "… donc, on confirme la commande ?"), sayA=t("Hello? Is anyone still there?", "Allô ? Il y a encore quelqu’un ?"))
    body = f"""
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="px" x="0" y="0" width="100%" height="100%"><feFlood x="12" y="12" width="2" height="2"/><feComposite width="26" height="26"/><feTile result="g"/><feComposite in="SourceGraphic" in2="g" operator="in"/><feMorphology operator="dilate" radius="13"/></filter></svg>
<section class="doc-band cut" id="top"><div class="wrap">
  <div class="crumbs"><a class="back-btn" href="index.html">← {t('Back to home', 'Retour à l’accueil')}</a></div>
  <div class="cut-h"><div><h1>{t('Cut the connection', 'Coupez la connexion')}</h1>
    <p class="msg" id="msg" aria-live="polite">{t('The same video call, on two networks. Cut the connection and see which call survives.', 'Le même appel vidéo, sur deux réseaux. Coupez la connexion et voyez quel appel survit.')}</p></div>
    <div class="ctl"><button type="button" class="go" id="cut">{t('Cut the connection', 'Couper la connexion')}</button><button type="button" class="alt" id="slow">{t('Just slow it down', 'La ralentir seulement')}</button><button type="button" class="go re" id="again" hidden>{t('Start again', 'Recommencer')}</button></div></div>
  <div class="calls">
    {call('A', t('Before', 'Avant'), t('The second connection exists, but nothing uses it', 'La deuxième connexion existe, mais rien ne l’utilise'))}
    {call('B', t('After', 'Après'), t('SD-WAN watches both connections', 'Le SD-WAN surveille les deux connexions'))}
  </div>
  <p class="src">{t('Simulation based on a project I led at Condor Electronics. The 1.5 seconds were measured in the lab before deployment. The 3 to 5 minutes are those of the former network.', 'Simulation tirée d’un projet que j’ai piloté chez Condor Electronics. Les 1,5 seconde ont été mesurées en laboratoire, avant le déploiement. Les 3 à 5 minutes sont celles de l’ancien réseau.')}</p>
</div></section>
<section class="sec15"><div class="wrap">
  <h2 class="xh">{t('What happens in 1.5 seconds', 'Ce qui se passe en 1,5 seconde')}</h2>
  <ol class="s15" id="s15">{''.join(f'<li><time>{a}</time><h3>{b}</h3><p>{c}</p></li>' for a, b, c in steps)}</ol>
  <div class="eng"><div><h3>{t('For technical readers', 'Pour les techniciens')}</h3><p>{t('The settings used in the project.', 'Les réglages utilisés dans le projet.')}</p><a class="btn primary" href="projects/sdwan.html">{t('See the full project', 'Voir le projet complet')}</a></div>
  <dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in tech)}</dl></div>
</div></section>
<script type="application/json" id="cutTxt">{json.dumps(txt, ensure_ascii=False)}</script>"""
    return layout(lang, "demo.html", t("Cut the connection · SD-WAN demo · Tarek Medjoub", "Coupez la connexion · Démo SD-WAN · Tarek Medjoub"),
                  t("The same video call on two networks: cut the connection and see which one survives. Interactive SD-WAN failover demo.", "Le même appel vidéo sur deux réseaux : coupez la connexion et voyez lequel survit. Démo interactive de bascule SD-WAN."),
                  body, jsonld=f'<link rel="stylesheet" href="{root}assets/css/demo.css?v={VER}">', extra_js=f'<script src="{root}assets/js/demo.js?v={VER}" defer></script>')

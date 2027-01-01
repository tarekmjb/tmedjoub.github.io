"""Homepage experience: one row per position, oldest first. Texts: parcours_data.py. Styles: .pa in assets/css/accueil.css."""
from parcours_data import postes


def parcours(t):
    keep = lambda s: s.replace("SD-WAN", "<span>SD-WAN</span>")  # never split over two lines
    return '<ol class="pa">' + "".join(
        f"<li><time>{p['date']}</time><div><h3>{p['title']}</h3><p><b>{p['org']}</b>, {p['place']}</p><p>{keep(p['context'])}</p></div>"
        f"<div><ul>{''.join(f'<li>{keep(x)}</li>' for x in p['tasks'])}</ul>"
        f"<p class=\"ou\" aria-label=\"{t('Tools and skills', 'Outils et compétences')}\">{''.join(f'<span>{x}</span> ' for x in p['tools'])}</p></div></li>"
        for p in postes(t)) + "</ol>"

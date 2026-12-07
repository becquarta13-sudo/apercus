import re, json, sys, html
EX=open('__import__('os').path.join(__import__('os').path.dirname(__file__),'..','exemple-boulangerie','index.html')').read()
CSS=EX[EX.index('<style>')+7:EX.index('</style>')]
U='https://images.unsplash.com/'
def img(i,w): return f'{U}{i}?w={w}&q=80&fm=jpg'
def build(d):
    css=CSS.replace('--bleu:#1f3a73','--bleu:'+d['accent']).replace('"Marcellus"',f'"{d["logoFont"]}"')
    fonts=''.join(f'<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/{f}">\n' for f in d['fonts'])
    maps='https://www.google.com/maps/search/?api=1&query='+d['q']
    trois=''.join(f'''      <div>
        <img src="{img(p,900)}" alt="{a} (photo d'illustration)">
        <h3>{t}</h3>
        <p>{c}</p>
      </div>\n''' for p,a,t,c in d['trois'])
    cites=''.join(f'      <figure><blockquote>« {html.escape(q,quote=False)} »</blockquote><figcaption>{w}</figcaption></figure>\n' for q,w in d['avis'])
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in d['heures'])
    liste=''.join(f'<li>{x}</li>' for x in d['liste'])
    paras=''.join(f'<p>{x}</p>' for x in d['presente'])
    cpar=''.join(f'<p>{x}</p>' for x in d['cmd'])
    tel=d['tel']; telh='+33'+tel.replace(' ','')[1:]
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Aperçu privé, à retirer à la mise en ligne -->
<meta name="robots" content="noindex">
<title>{d['nom']}, {d['metier'].lower()} à Marseille {d['arr']}</title>
<meta name="description" content="{d['desc']}">
{fonts}<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/lora@5/500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<style>{css}</style>
</head>
<body>

<header class="haut">
  <div class="large">
    <a class="logo" href="#">{d['logo']}</a>
    <nav class="menu" aria-label="Menu">
      <a href="#{d['ancre1']}">{d['menu1']}</a>
      <a href="#commandes">{d['menu2']}</a>
      <a href="#avis">Avis</a>
      <a href="#venir">Horaires et accès</a>
    </nav>
    <a class="tel" href="tel:{telh}">{tel}</a>
  </div>
</header>

<section class="photo-une">
  <img src="{img(d['hero'],2000)}" alt="{d['heroAlt']} (photo d'illustration)">
  <div class="large">
    <p class="lieu">{d['metier']}, {d['quartier']}</p>
    <h1>{d['nom']}</h1>
    <p class="horaire">{d['accroche']}</p>
  </div>
</section>

<main>
  <section class="presente large" id="{d['ancre1']}">
    <img src="{img(d['photoP'],1200)}" alt="{d['photoPAlt']} (photo d'illustration)">
    <div>
      <h2>{d['titreP']}</h2>
      {paras}
      <ul>{liste}</ul>
    </div>
  </section>

  <section class="vitrine large">
    <h2>{d['titre3']}</h2>
    <div class="trois">
{trois}    </div>
  </section>

  <section class="commandes" id="commandes">
    <div class="large">
      <div>
        <h2>{d['titreC']}</h2>
        {cpar}
        <a class="bouton" href="tel:{telh}">{d['boutonC']} : {tel}</a>
      </div>
      <img src="{img(d['photoC'],1200)}" alt="{d['photoCAlt']} (photo d'illustration)">
    </div>
  </section>

  <section class="avis large" id="avis">
    <div class="tete">
      <h2>Ce qu'en disent les clients</h2>
      <p class="note"><b>{d['note']} sur 5</b> sur {d['nbavis']} avis Google</p>
    </div>
    <div class="citations">
{cites}    </div>
  </section>

  <section class="venir large" id="venir">
    <div class="grille">
      <div>
        <h2>Nous trouver</h2>
        <address>{d['adresse']}<br>{d['cp']} Marseille</address>
        <p><a class="lien" href="tel:{telh}">{tel}</a></p>
        <p><a class="lien" href="{maps}" target="_blank" rel="noopener">Voir l'itinéraire</a></p>
        <p class="plus">{d['plus']}</p>
      </div>
      <div>
        <h2>Horaires</h2>
        <table>{rows}</table>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="large">
    <span>{d['nom']}, {d['adresse']}, {d['cp']} Marseille. Photos d'illustration.</span>
    <button type="button" onclick="document.getElementById('legal').showModal()">Mentions légales</button>
  </div>
</footer>

<dialog id="legal" aria-labelledby="t-legal">
  <h2 id="t-legal">Mentions légales</h2>
  <p><strong>Éditeur :</strong> {d['nom']}, [forme juridique], {d['adresse']}, {d['cp']} Marseille. SIRET [à compléter]. Téléphone : {tel}.</p>
  <p><strong>Hébergeur :</strong> GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
  <p><strong>Photos :</strong> photos d'illustration Unsplash (licence Unsplash), à remplacer par celles de la boutique.</p>
  <p><strong>Notes et avis :</strong> Google.</p>
  <p><strong>Données personnelles :</strong> ce site ne collecte aucune donnée et n'utilise pas de cookies de suivi.</p>
  <p>Site réalisé par Auguste Becquart.</p>
  <form method="dialog"><button>Fermer</button></form>
</dialog>

<nav class="barre" aria-label="Contact rapide">
  <a class="a" href="tel:{telh}">Appeler</a>
  <a class="b" href="{maps}" target="_blank" rel="noopener">Itinéraire</a>
</nav>

<script type="application/ld+json">
{json.dumps({"@context":"https://schema.org","@type":d['schema'],"name":d['nom'],"telephone":telh,"address":{"@type":"PostalAddress","streetAddress":d['adresse'],"postalCode":d['cp'],"addressLocality":"Marseille","addressCountry":"FR"},"aggregateRating":{"@type":"AggregateRating","ratingValue":d['note'].replace(',','.'),"reviewCount":d['nbavis']}},ensure_ascii=False)}
</script>
</body>
</html>
'''
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); out=sys.argv[2]
    import os; os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w').write(build(d)); print('ok',out)

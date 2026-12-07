import re, json, sys, html
import os
EX=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','exemple-boulangerie','index.html')).read()
CSS=EX[EX.index('<style>')+7:EX.index('</style>')]

VARIANTES={
'A':'',
'B':"""
/* Variante B : en-tête blanc, photo d'ouverture coupée en deux, mosaïque, avis sur bandeau coloré */
.v-B .haut{position:static;background:#fff;color:var(--texte);border-bottom:1px solid var(--ligne)}
.v-B .logo,.v-B .tel{color:var(--texte)}
.v-B .menu a{color:var(--doux)}
.v-B .tel{border-left-color:var(--ligne)}
.v-B .photo-une{display:grid;grid-template-columns:1fr 1.25fr;height:auto;min-height:0}
.v-B .photo-une::after{display:none}
.v-B .photo-une img{height:560px}
.v-B .photo-une .large{position:static;order:-1;max-width:none;margin:0;background:var(--bleu);color:#fff;padding:64px 56px;display:flex;flex-direction:column;justify-content:center}
.v-B .trois{grid-template-columns:1.6fr 1fr 1fr}
.v-B .trois>div:first-child img{aspect-ratio:4/5}
.v-B .trois>div:not(:first-child) img{aspect-ratio:3/4}
.v-B .avis{max-width:none;background:var(--bleu);color:#fff;padding:88px max(24px,calc((100% - 1092px)/2))}
.v-B .avis .note,.v-B .avis .note b,.v-B .citations figcaption{color:rgba(255,255,255,.8)}
.v-B .commandes{background:transparent}
@media (max-width:860px){.v-B .photo-une{grid-template-columns:1fr}.v-B .photo-une img{height:300px}.v-B .photo-une .large{order:1;padding:40px 24px}.v-B .trois{grid-template-columns:1fr}.v-B .avis{padding:56px 24px}}
""",
'C':"""
/* Variante C : texte d'ouverture dans un encart clair sur la photo, présentation inversée, photos en paysage */
.v-C .photo-une::after{background:linear-gradient(to bottom,rgba(20,14,8,.45),rgba(20,14,8,0) 30%)}
.v-C .photo-une .large{left:max(24px,calc((100% - 1092px)/2));right:auto;max-width:520px;margin:0;background:var(--fond);color:var(--texte);padding:36px 40px;bottom:48px}
.v-C .presente>img{order:2}
.v-C .trois img{aspect-ratio:3/2}
.v-C .commandes{background:transparent;border-top:1px solid var(--ligne);border-bottom:1px solid var(--ligne)}
.v-C .commandes .large{grid-template-columns:1fr 1.1fr}
.v-C .commandes img{order:-1}
.v-C .citations blockquote{border-left:3px solid var(--bleu);padding-left:18px}
@media (max-width:860px){.v-C .photo-une .large{left:16px;right:16px;max-width:none;padding:24px;bottom:20px}.v-C .presente>img,.v-C .commandes img{order:0}}
"""}
U='https://images.unsplash.com/'
def img(i,w): return f'{U}{i}?w={w}&q=80&fm=jpg'
def build(d):
    v=d.get('variante','A')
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
    if d.get('adresse'):
        adresse_bloc=f'''<address>{d['adresse']}<br>{d['cp']} Marseille</address>
        <p><a class="lien" href="tel:{telh}">{tel}</a></p>
        <p><a class="lien" href="{maps}" target="_blank" rel="noopener">Voir l'itinéraire</a></p>'''
        lieu_pied=f"{d['adresse']}, {d['cp']} Marseille"; lieu_legal=lieu_pied
        barre2=f'<a class="b" href="{maps}" target="_blank" rel="noopener">Itinéraire</a>'
    else:
        adresse_bloc=f'''<p style="font-size:18px">Sur commande, par téléphone.</p>
        <p><a class="lien" href="tel:{telh}">{tel}</a></p>'''
        lieu_pied=d.get('pied','sur commande'); lieu_legal='[adresse]'
        barre2=f'<a class="b" href="sms:{telh}">SMS</a>'
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Aperçu privé, à retirer à la mise en ligne -->
<meta name="robots" content="noindex">
<title>{d['nom']}, {d['metier'].lower()}{(' à Marseille '+d['arr']) if d.get('adresse') else ''}</title>
<meta name="description" content="{d['desc']}">
{fonts}<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/lora@5/500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/open-sans@5/600.css">
<style>{css}{VARIANTES[v]}</style>
</head>
<body class="v-{v}">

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
        {adresse_bloc}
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
    <span>{d['nom']}, {lieu_pied}. Photos d'illustration.</span>
    <button type="button" onclick="document.getElementById('legal').showModal()">Mentions légales</button>
  </div>
</footer>

<dialog id="legal" aria-labelledby="t-legal">
  <h2 id="t-legal">Mentions légales</h2>
  <p><strong>Éditeur :</strong> {d['nom']}, [forme juridique], {lieu_legal}. SIRET [à compléter]. Téléphone : {tel}.</p>
  <p><strong>Hébergeur :</strong> GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
  <p><strong>Photos :</strong> photos d'illustration Unsplash (licence Unsplash), à remplacer par celles de la boutique.</p>
  <p><strong>Notes et avis :</strong> Google.</p>
  <p><strong>Données personnelles :</strong> ce site ne collecte aucune donnée et n'utilise pas de cookies de suivi.</p>
  <p>Site réalisé par Auguste Becquart.</p>
  <form method="dialog"><button>Fermer</button></form>
</dialog>

<nav class="barre" aria-label="Contact rapide">
  <a class="a" href="tel:{telh}">Appeler</a>
  {barre2}
</nav>

<script type="application/ld+json">
{json.dumps({"@context":"https://schema.org","@type":d['schema'],"name":d['nom'],"telephone":telh,**({"address":{"@type":"PostalAddress","streetAddress":d['adresse'],"postalCode":d['cp'],"addressLocality":"Marseille","addressCountry":"FR"}} if d.get('adresse') else {}),"aggregateRating":{"@type":"AggregateRating","ratingValue":d['note'].replace(',','.'),"reviewCount":d['nbavis']}},ensure_ascii=False)}
</script>
</body>
</html>
'''
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); out=sys.argv[2]
    import os; os.makedirs(os.path.dirname(out),exist_ok=True)
    open(out,'w').write(build(d)); print('ok',out)

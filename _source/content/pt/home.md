---
title: "Início"
description: "Carmo Meireles, escritora. Histórias de natureza e de família, haiku e chá. Autora de «Nem Todos os Pássaros Querem Voar» (Cordel d'Prata, 2026)."
---

<section class="hero hero-arch" markdown="1">
<div class="hero-text" markdown="1">
<p class="kicker">Escritora · Leça do Balio</p>

# Olá, sou a&nbsp;Carmo.&nbsp;🌻

<p class="hero-sub">Escrevo histórias de natureza e de família, haiku e sobre chá.</p>

{{ blocks.actions() }}
</div>
{% set ph = img('images/forest-portrait.jpg') %}{% if ph %}<figure class="hero-photo"><span class="stamp" aria-hidden="true">{{ site.season.kanji }}<span>亀鷺</span></span><img src="{{ ph }}" alt="Carmo Meireles numa mata, a olhar para as copas das árvores" width="900" height="1125"></figure>{% endif %}
</section>

<div class="home-grid" markdown="1">
<div class="home-main" markdown="1">

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. O meu primeiro romance.") }}

<section class="feature tartaruga" markdown="1">
## A tartaruga e a garça

O meu espaço no Substack, onde escrevo sobre chá, livros, criatividade e haiku. [Saber mais →]({{ url_for('tea') }})
</section>

</div>

<section class="feature" markdown="1">
## Um haiku por dia

Desde outubro de 2026 escrevo um haiku por dia, ao ritmo das estações de Portugal. [Ler mais haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.poems(["gorreana"]) }}
</section>

</div>

{{ blocks.latest_posts(3) }}

{{ blocks.subscribe() }}

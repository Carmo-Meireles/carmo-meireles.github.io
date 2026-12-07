---
title: "Início"
description: "Carmo Meireles, escritora. Histórias de natureza e de família, haiku e chá. Autora de «Nem Todos os Pássaros Querem Voar» (Cordel d'Prata, 2026)."
---

<section class="hero" markdown="1">
<p class="kicker">Escritora · Leça do Balio</p>

# Olá, sou a Carmo. Escrevo histórias de natureza e de família, haiku e sobre chá. 🌻

{{ blocks.actions() }}
</section>

{% set ph = img('images/forest.jpg') %}{% if ph %}<figure class="photo"><img src="{{ ph }}" alt="Carmo Meireles numa mata, a olhar para as copas das árvores" width="1600" height="1067"></figure>{% endif %}

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. O meu primeiro romance.") }}

<section class="feature" markdown="1">
## Um haiku por dia

Desde outubro de 2026 escrevo um haiku por dia, ao ritmo das estações de Portugal. [Ler mais haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.poems(["gorreana"]) }}
</section>

<section class="feature" markdown="1">
## A tartaruga e a garça

O meu espaço no Substack, onde escrevo sobre chá, livros, criatividade e haiku. [Saber mais →]({{ url_for('tea') }})
</section>

{{ blocks.latest_posts(3) }}

{{ blocks.subscribe() }}

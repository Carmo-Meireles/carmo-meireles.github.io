---
title: "Início"
description: "Carmo Meireles, escritora. Histórias de natureza e de família, haiku e chá. Autora de «Nem Todos os Pássaros Querem Voar» (Cordel d'Prata, 2026)."
---

<section class="hero hero-arch" markdown="1">
<div class="hero-text" markdown="1">
<p class="kicker">Escritora · Leça do Balio</p>

# Olá, sou a&nbsp;Carmo.&nbsp;🌻

<p class="hero-sub">Escrevo histórias de natureza e de família, haiku e sobre chá.</p>

<p class="actions"><a class="btn" href="{{ url_for('writing') }}#cartas">{{ t.read }}</a> <a class="text-link" href="{{ url_for('about') }}">{{ t.more_about }} →</a></p>
</div>
{% set ph = img('images/forest-portrait.jpg') %}{% if ph %}<figure class="hero-photo"><img src="{{ ph }}" alt="Carmo Meireles numa mata, a olhar para as copas das árvores" width="900" height="1125"></figure>{% endif %}
</section>

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. O meu primeiro romance.") }}

<section class="feature" markdown="1">
## Haiku

Escrevo um haiku por dia, ao ritmo das estações. [Todos os haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.haiku_carousel() }}
</section>

{{ blocks.latest_posts(3) }}

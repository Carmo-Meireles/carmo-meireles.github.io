---
title: "Home"
description: "Carmo Meireles, Portuguese writer. Stories of nature and family, haiku and tea. Author of the novel Nem Todos os Pássaros Querem Voar (Cordel d'Prata, 2026)."
---

<section class="hero hero-arch" markdown="1">
<div class="hero-text" markdown="1">
<p class="kicker">Writer · Leça do Balio, Portugal</p>

# Hi, I’m&nbsp;Carmo.&nbsp;🌻

<p class="hero-sub">I write stories of nature and family, haiku, and about tea.</p>

<p class="actions"><a class="btn" href="{{ url_for('writing') }}#cartas">{{ t.read }}</a> <a class="text-link" href="{{ url_for('about') }}">{{ t.more_about }} →</a></p>
</div>
{% set ph = img('images/forest-portrait.jpg') %}{% if ph %}<figure class="hero-photo"><img src="{{ ph }}" alt="Carmo Meireles in a wood, looking up at the trees" width="900" height="1125"></figure>{% endif %}
</section>

{{ blocks.book("Two bird sisters are separated on the day they learn to fly. My first novel, written in Portuguese.") }}

<section class="feature" markdown="1">
## Haiku

I write a haiku a day, following the seasons. Written in Portuguese, with my English versions. [All haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.haiku_carousel() }}
</section>

{{ blocks.latest_posts(3) }}

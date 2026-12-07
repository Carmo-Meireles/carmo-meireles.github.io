---
title: "Home"
description: "Carmo Meireles, Portuguese writer. Stories of nature and family, haiku and tea. Author of the novel Nem Todos os Pássaros Querem Voar (Cordel d'Prata, 2026)."
---

<section class="hero hero-arch" markdown="1">
<div class="hero-text" markdown="1">
<p class="kicker">Writer · Leça do Balio, Portugal</p>

# Hi, I’m&nbsp;Carmo.&nbsp;🌻

<p class="hero-sub">I write stories of nature and family, haiku, and about tea.</p>

{{ blocks.actions() }}
</div>
{% set ph = img('images/forest-portrait.jpg') %}{% if ph %}<figure class="hero-photo"><span class="stamp" aria-hidden="true">{{ site.season.kanji }}<span>亀鷺</span></span><img src="{{ ph }}" alt="Carmo Meireles in a wood, looking up at the trees" width="900" height="1125"></figure>{% endif %}
</section>

<div class="home-grid" markdown="1">
<div class="home-main" markdown="1">

{{ blocks.book("Two bird sisters are separated on the day they learn to fly. My first novel, written in Portuguese.") }}

<section class="feature tartaruga" markdown="1">
## The Turtle and the Heron

*A tartaruga e a garça* is my space on Substack, where I write about tea, books, creativity and haiku. [Find out more →]({{ url_for('tea') }})
</section>

</div>

<section class="feature" markdown="1">
## A haiku a day

Since October 2026 I have written a haiku a day, following the seasons of Portugal. [Read more haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.poems(["gorreana"]) }}
</section>

</div>

{{ blocks.latest_posts(3) }}

{{ blocks.subscribe() }}

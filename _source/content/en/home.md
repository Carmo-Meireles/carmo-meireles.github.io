---
title: "Home"
description: "Carmo Meireles, Portuguese writer. Stories of nature and family, haiku and tea. Author of the novel Nem Todos os Pássaros Querem Voar (Cordel d'Prata, 2026)."
---

<section class="hero" markdown="1">
<p class="kicker">Writer · Leça do Balio, Portugal</p>

# Hi, I'm Carmo. I write stories of nature and family, haiku, and about tea. 🌻

{{ blocks.actions() }}
</section>

{% set ph = img('images/forest.jpg') %}{% if ph %}<figure class="photo"><img src="{{ ph }}" alt="Carmo Meireles in a wood, looking up at the trees" width="1600" height="1067"></figure>{% endif %}

{{ blocks.book("Two bird sisters are separated on the day they learn to fly. My first novel, written in Portuguese.") }}

<section class="feature" markdown="1">
## A haiku a day

Since October 2026 I have written a haiku a day, following the seasons of Portugal. [Read more haiku →]({{ url_for('writing') }}#haiku)

{{ blocks.poems(["gorreana"]) }}
</section>

<section class="feature" markdown="1">
## The Turtle and the Heron

*A tartaruga e a garça* is my space on Substack, where I write about tea, books, creativity and haiku. [Find out more →]({{ url_for('tea') }})
</section>

{{ blocks.latest_posts(3) }}

{{ blocks.subscribe() }}

---
title: "Writing"
description: "Books and poetry by Carmo Meireles: the novel Nem Todos os Pássaros Querem Voar, haiku and haiga, and her next novel, A Nascente."
---

# Writing

{{ blocks.book("Two bird sisters are separated on the day they learn to fly. A story of nature and family, written in Portuguese.") }}

<section class="feature" markdown="1" id="nascente">
## In progress: <cite>A Nascente</cite> (The Spring)

My second novel. I go back to water, to women and to the stories of northern Portugal. Publishers and agents: [get in touch]({{ url_for('about') }}#contacto).
</section>

<section class="feature" markdown="1" id="cartas">
## {{ t.letters_title }}

{{ t.letters_intro }}

{{ blocks.latest_posts(60, heading=False) }}
</section>

<section class="feature" markdown="1" id="haiku">
## Haiku

I have written a haiku a day since October 2026, following the seasons of Portugal. These are the ones already published, in Portuguese with my English versions.

{{ blocks.haiku_carousel() }}
</section>

{{ blocks.subscribe() }}

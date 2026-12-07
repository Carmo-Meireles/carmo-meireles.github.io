---
title: "Writing"
description: "Letters by Carmo Meireles on writing, creativity, contests and her novel in progress, A Nascente. And her haiku."
---

# Writing

<p class="lead">I write novels, short stories and haiku. Here is my book, what I write about the process, and what comes next.</p>

## The book

{{ blocks.book("Two bird sisters are separated on the day they learn to fly. A story of nature and family, about loneliness and abandonment. Written in Portuguese.") }}

{{ blocks.latest_posts(60, kind='nem-todos-os-passaros-querem-voar', heading=False) }}

<section class="feature" markdown="1" id="cartas">
## On writing

{{ sections['escrita'].about[lang] }}

{{ blocks.latest_posts(60, kind='escrita', heading=False) }}
</section>

<section class="feature" markdown="1" id="haiku">
## Haiku

The haiku from my tea tastings, in Portuguese with my English versions.

{{ blocks.haiku_carousel() }}
</section>

<section class="feature" markdown="1" id="nascente">
## In progress: <cite>A Nascente</cite> (The Spring)

My second novel. I go back to water, to women and to the stories of northern Portugal. Publishers and agents: [get in touch]({{ url_for('about') }}#contacto).
</section>

{{ blocks.subscribe() }}

---
title: "Writing"
description: "Letters by Carmo Meireles on writing, creativity, contests and her novel in progress, A Nascente. And her haiku."
---

# Writing

<p class="lead">{{ sections['escrita'].about[lang] }}</p>

{{ blocks.latest_posts(60, kind='escrita', heading=False) }}

<section class="feature" markdown="1" id="haiku">
## Haiku

I have written a haiku a day since October 2026, following the seasons of Portugal. These are the ones already published, in Portuguese with my English versions.

{{ blocks.haiku_carousel() }}
</section>

<section class="feature" markdown="1" id="nascente">
## In progress: <cite>A Nascente</cite> (The Spring)

My second novel. I go back to water, to women and to the stories of northern Portugal. Publishers and agents: [get in touch]({{ url_for('about') }}#contacto).
</section>

{{ blocks.subscribe() }}

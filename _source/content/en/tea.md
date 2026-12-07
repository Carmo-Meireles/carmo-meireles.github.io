---
title: "Tea"
description: "The Turtle and the Heron (A tartaruga e a garça): tea tastings, books and haiku by Carmo Meireles, on Substack and Instagram."
---

# Tea

<p class="lead">Every two weeks I taste a tea and write about it: where it comes from, the five stages of tasting, three words, a score out of 10, a haiku and a book to go with it.</p>

{% set puer = img('images/haiga/puer.en.jpg') %}{% if puer %}<figure class="haiga-figure"><img src="{{ puer }}" alt="from fungal earth / the bare oak rises — / pu'er, one more sip" width="802" height="1402" loading="lazy"><figcaption>Tasting No. 04 · Pu'er · haiga drawn by me</figcaption></figure>{% endif %}

## Tea letters

{% if posts | selectattr('kind', 'equalto', 'cha') | list %}{{ blocks.latest_posts(60, kind='cha', heading=False) }}{% else %}
- [Tasting No. 01 · Hysson, Gorreana (Azores)](https://carmooo.substack.com/p/prova-n-01-hysson-da-gorreana)
- Tasting No. 02 · Pai Mu Tan
- Tasting No. 03 · Matcha, Kagoshima
- Tasting No. 04 · Pu'er
{% endif %}

## The tasting haiku

{{ blocks.haiku_carousel(["gorreana", "pai-mu-tan", "matcha", "puer"]) }}

{{ blocks.instagram("tea") }}

{{ blocks.subscribe() }}

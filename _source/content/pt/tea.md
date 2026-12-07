---
title: "Chá"
description: "A tartaruga e a garça: provas de chá, livros e haiku de Carmo Meireles, no Substack e no Instagram."
---

# Chá

<p class="lead">De duas em duas semanas faço uma prova de chá e escrevo sobre ela: de onde vem o chá, as cinco etapas da prova, três palavras, uma nota de 0 a 10, um haiku e um livro para o acompanhar.</p>

{% set puer = img('images/haiga/puer.pt.jpg') %}{% if puer %}<figure class="haiga-figure"><img src="{{ puer }}" alt="da terra com fungos / brota o carvalho despido — / pu'er, mais um gole" width="802" height="1402" loading="lazy"><figcaption>Prova n.º 04 · Pu'er · haiga desenhado por mim</figcaption></figure>{% endif %}

## Cartas sobre chá

{% if posts | selectattr('kind', 'equalto', 'cha') | list %}{{ blocks.latest_posts(60, kind='cha', heading=False) }}{% else %}
- [Prova n.º 01 · Hysson, Gorreana (Açores)](https://carmooo.substack.com/p/prova-n-01-hysson-da-gorreana)
- Prova n.º 02 · Pai Mu Tan
- Prova n.º 03 · Matcha, Kagoshima
- Prova n.º 04 · Pu'er
{% endif %}

## Os haiku das provas

{{ blocks.haiku_carousel(["gorreana", "pai-mu-tan", "matcha", "puer"]) }}

{{ blocks.instagram("tea") }}

{{ blocks.subscribe() }}

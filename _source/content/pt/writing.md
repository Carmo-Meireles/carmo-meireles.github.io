---
title: "Escrita"
description: "Os livros e a poesia de Carmo Meireles: o romance «Nem Todos os Pássaros Querem Voar», haiku e haiga, e o próximo romance, «A Nascente»."
---

# Escrita

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. Uma história de natureza e de família, escrita em português.") }}

<section class="feature" markdown="1" id="nascente">
## Em escrita: «A Nascente»

O meu segundo romance. Volto à água, às mulheres e às histórias do Norte. Se és editora ou agente, [fala comigo]({{ url_for('about') }}#contacto).
</section>

<section class="feature" markdown="1" id="cartas">
## {{ t.letters_title }}

{{ t.letters_intro }}

{{ blocks.latest_posts(60, heading=False) }}
</section>

<section class="feature" markdown="1" id="haiku">
## Haiku

Escrevo um haiku por dia desde outubro de 2026, ao ritmo das estações de Portugal. Aqui ficam os que já publiquei.

{{ blocks.haiku_carousel() }}
</section>

{{ blocks.subscribe() }}

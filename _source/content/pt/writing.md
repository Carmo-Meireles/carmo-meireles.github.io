---
title: "Escrita"
description: "Os livros e a poesia de Carmo Meireles: o romance «Nem Todos os Pássaros Querem Voar», haiku e haiga, e o próximo romance, «A Nascente»."
---

# Escrita

{% set ph = img('images/reading.jpg') %}{% if ph %}<figure class="photo"><img src="{{ ph }}" alt="Carmo Meireles a ler, sentada numa escadaria de madeira ao sol" width="1600" height="1066"></figure>{% endif %}

## Romance

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. Uma história de natureza e de família, escrita em português.") }}

<section class="feature" markdown="1" id="nascente">
## Em escrita: «A Nascente»

O meu segundo romance. Volto à água, às mulheres e às histórias do Norte. Se és editora ou agente, [fala comigo]({{ url_for('about') }}#contacto).
</section>

<section class="feature" markdown="1" id="haiku">
## Haiku e haiga

Desde outubro de 2026 escrevo um haiku por dia, ao ritmo das estações de Portugal. Junto alguns a fotografias minhas, à maneira do haiga: a imagem e o poema conversam, sem se explicarem um ao outro.

{{ blocks.poems() }}
</section>

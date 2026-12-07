---
title: "Escrita"
description: "Cartas de Carmo Meireles sobre escrita, criatividade, concursos e o romance em curso, «A Nascente». E os seus haiku."
---

# Escrita

<p class="lead">Escrevo romances, contos e haiku. Aqui fica o meu livro, o que escrevo sobre o processo e o que vem a seguir.</p>

## O livro

{{ blocks.book("A história de duas irmãs-pássaro separadas no dia em que aprendem a voar. Uma história de natureza e de família, sobre solidão e abandono.") }}

{{ blocks.latest_posts(60, kind='nem-todos-os-passaros-querem-voar', heading=False) }}

<section class="feature" markdown="1" id="cartas">
## Sobre escrita

{{ sections['escrita'].about[lang] }}

{{ blocks.latest_posts(60, kind='escrita', heading=False) }}
</section>

<section class="feature" markdown="1" id="haiku">
## Haiku

Os haiku das minhas provas de chá.

{{ blocks.haiku_carousel() }}
</section>

<section class="feature" markdown="1" id="nascente">
## Em escrita: «A Nascente»

O meu segundo romance. Volto à água, às mulheres e às histórias do Norte. Se és editora ou agente, [fala comigo]({{ url_for('about') }}#contacto).
</section>

{{ blocks.subscribe() }}

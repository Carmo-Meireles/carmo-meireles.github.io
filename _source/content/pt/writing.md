---
title: "Escrita"
description: "Cartas de Carmo Meireles sobre escrita, criatividade, concursos e o romance em curso, «A Nascente». E os seus haiku."
---

# Escrita

<p class="lead">{{ sections['escrita'].about[lang] }}</p>

{{ blocks.latest_posts(60, kind='escrita', heading=False) }}

<section class="feature" markdown="1" id="haiku">
## Haiku

Escrevo um haiku por dia desde outubro de 2026, ao ritmo das estações de Portugal. Aqui ficam os que já publiquei.

{{ blocks.haiku_carousel() }}
</section>

<section class="feature" markdown="1" id="nascente">
## Em escrita: «A Nascente»

O meu segundo romance. Volto à água, às mulheres e às histórias do Norte. Se és editora ou agente, [fala comigo]({{ url_for('about') }}#contacto).
</section>

{{ blocks.subscribe() }}

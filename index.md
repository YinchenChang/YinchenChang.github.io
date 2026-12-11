---
layout: page
title: Andy Chang
lang: en
alt: /zh/
permalink: /
---

<div class="site-notice"><b>Under construction</b>This site is still being built; layout and content will keep changing. Suggestions are welcome on the <a href="{{ '/comments/' | relative_url }}">discussion board</a>.</div>

<p class="home-intro">I study AI compute as an economic system: what a gigawatt of capacity can earn, where each dollar of AI capital spending goes, and which parts of the supply chain keep their share.</p>

<div class="section-label">Start here</div>
<div class="cards">
  <a class="card" href="{{ '/map/' | relative_url }}"><b>AI Investment Maps</b><span>Three maps: compute, software AI and physical AI, with links to the models behind each company.</span></a>
  <a class="card" href="{{ '/writing/' | relative_url }}"><b>Writing</b><span>A weekly note on what the research found, with the key charts.</span></a>
</div>

<div class="section-label">Industry ledgers (-nomics)</div>
{% include nomics_cards.html lang="en" %}
<p class="footer-note">Read-only pages in Chinese; every figure traces to a recalculated workbook.</p>

<div class="section-label">Latest</div>
{% include post_index.html lang="en" limit=5 %}

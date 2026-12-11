---
layout: page
title: AI Investment Maps
permalink: /map/
lang: en
alt: /zh/map/
---

Three maps of the AI economy. **Compute** follows the money from demand for AI services down through data centers into chips, memory, networks, factories and tools. **Software AI** asks which software businesses AI grows and which it squeezes. **Physical AI** covers robotaxis, smart cars, robots and the parts they share. Open a layer and click a company to open its page: what it does, where it sits, its rating and model. Company pages are in Chinese; Taiwan-listed companies show company information only, without target price or upside. Companies in grey are on the map but have no model yet. Above the tabs are the five industry ledgers (-nomics) behind the maps; they open as read-only pages in Chinese.

<div class="section-label">Industry ledgers behind the maps</div>
{% include nomics_cards.html lang="en" %}

<nav class="map-tabs" role="tablist">
  <a href="#compute" data-tab="compute">Compute</a>
  <a href="#software" data-tab="software">Software AI</a>
  <a href="#physical" data-tab="physical">Physical AI</a>
</nav>

<section class="map-panel" id="compute" markdown="0">
{% include map.html lang="en" %}
<p class="footer-note">AI Compute Map {{ site.data.coverage.map_version }}: {{ site.data.coverage.items.size }} companies, refreshed weekly; figures are as of each model's build date.</p>
</section>

<section class="map-panel" id="software" markdown="0">
<div class="map-nomics"><a href="{{ '/nomics/adoptonomics/' | relative_url }}">Adoptonomics</a><span data-new="2026-12-11"></span>: how much AI is used, how deeply, what it costs and what it returns. Read-only page (in Chinese).</div>
{% include map_ext.html lang="en" data=site.data.map_software %}
<p class="footer-note">AI Software Map {{ site.data.map_software.version }}: {{ site.data.map_software.n }} companies, {{ site.data.map_software.n_model }} with models; prices {{ site.data.map_software.prices }}.</p>
</section>

<section class="map-panel" id="physical" markdown="0">
<div class="map-nomics"><a href="{{ '/nomics/robonomics/' | relative_url }}">Robonomics</a><span data-new="2026-12-11"></span>: do deployments, usage per unit and component makers' revenue add up across the three layers? Read-only page (in Chinese).</div>
{% include map_ext.html lang="en" data=site.data.map_physical %}
<p class="footer-note">Physical AI Map {{ site.data.map_physical.version }}: {{ site.data.map_physical.n }} companies, {{ site.data.map_physical.n_model }} valued; prices {{ site.data.map_physical.prices }}.</p>
</section>

{% include map_tabs.html %}

<p class="footer-note">A blinking NEW marks companies updated in the past 7 days. Not investment advice.</p>

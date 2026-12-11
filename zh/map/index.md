---
layout: page
title: AI 投資地圖
permalink: /zh/map/
lang: zh
alt: /map/
---

三張地圖看 AI 經濟。**算力**：錢從最上層對 AI 服務的需求進來，往下流經資料中心，進到晶片、記憶體、網通、晶圓廠與設備。**軟體 AI**：AI 讓哪些軟體生意變大、哪些被壓縮。**實體 AI**：Robotaxi、智慧車、機器人，以及它們共用的零組件。點開每一層，再點公司名稱，就能打開該公司的個股頁：在做什麼、在產業鏈的位置、評等與模型。台股只列公司資料，不列目標價與上檔空間。灰字公司已列在地圖上，但尚未建模型。地圖上方是背後的五本產業帳（nomics），點開是唯讀網頁。

<div class="section-label">地圖背後的產業帳</div>
{% include nomics_cards.html lang="zh" %}

<nav class="map-tabs" role="tablist">
  <a href="#compute" data-tab="compute">算力</a>
  <a href="#software" data-tab="software">軟體 AI</a>
  <a href="#physical" data-tab="physical">實體 AI</a>
</nav>

<section class="map-panel" id="compute" markdown="0">
{% include map.html lang="zh" %}
<p class="footer-note">AI 算力地圖 {{ site.data.coverage.map_version }}：{{ site.data.coverage.items.size }} 家公司，每週更新；數字以各模型建檔日為準。</p>
</section>

<section class="map-panel" id="software" markdown="0">
<div class="map-nomics"><a href="{{ '/nomics/adoptonomics/' | relative_url }}">Adoptonomics：AI 滲透與閉環帳</a><span data-new="2026-12-11"></span>　AI 用了多少、用得多深、花了多少錢、拿回多少回報。</div>
{% include map_ext.html lang="zh" data=site.data.map_software %}
<p class="footer-note">AI 軟體地圖 {{ site.data.map_software.version }}：{{ site.data.map_software.n }} 家公司，其中 {{ site.data.map_software.n_model }} 家有個股模型；價格日 {{ site.data.map_software.prices }}。</p>
</section>

<section class="map-panel" id="physical" markdown="0">
<div class="map-nomics"><a href="{{ '/nomics/robonomics/' | relative_url }}">Robonomics：實體 AI 三層對帳</a><span data-new="2026-12-11"></span>　終端部署量、每台用量與零組件廠營收，三層對不對得起來。</div>
{% include map_ext.html lang="zh" data=site.data.map_physical %}
<p class="footer-note">實體 AI 地圖 {{ site.data.map_physical.version }}：{{ site.data.map_physical.n }} 家公司，其中 {{ site.data.map_physical.n_model }} 家有估值；收盤日 {{ site.data.map_physical.prices }}。</p>
</section>

{% include map_tabs.html %}

<p class="footer-note">7 天內有更新的公司會顯示閃動的 NEW。研究整理，非投資建議。</p>

/* Macro Desk Showcase — bilingual */

const I18N = {
  zh: {
    title: "宏观研究样本展厅",
    docTitle: "Macro Desk Showcase · 宏观研究样本展厅",
    lede: '这是 <a href="https://github.com/MinjieDING/macro-desk">macro-desk</a> 技能的工作样例。展示样本覆盖 <strong>2025年6月～2026年7月初</strong>。',
    browse: "浏览样本",
    skill: "Skill 仓库",
    search: "搜索",
    searchPh: "标题 / 指标 / 主题",
    genre: "体裁",
    genreAll: "全部体裁",
    region: "区域",
    regionAll: "全部区域",
    featured: "仅看精选样本",
    count: (n) => `当前 ${n} 篇`,
    emptyList: "没有匹配样本。可取消「仅看精选样本」。",
    emptyDetail: "选择左侧一篇样本查看正文。",
    byline: "Macro Desk · 研究学习样本",
    featuredTag: "精选",
    statNotes: "展示样本",
    statFeatured: "精选样本",
    statGenres: "体裁类别",
    statRegions: "覆盖区域",
    loadFail: (m) => `加载失败：${m}`,
  },
  en: {
    title: "Macro Research Showcase",
    docTitle: "Macro Desk Showcase · Macro Research Samples",
    lede: 'This is a working sample of the <a href="https://github.com/MinjieDING/macro-desk">macro-desk</a> skill. Samples cover <strong>Jun 2025 – early Jul 2026</strong>.',
    browse: "Browse samples",
    skill: "Skill repo",
    search: "Search",
    searchPh: "Title / indicator / theme",
    genre: "Genre",
    genreAll: "All genres",
    region: "Region",
    regionAll: "All regions",
    featured: "Featured only",
    count: (n) => `${n} notes`,
    emptyList: "No matches. Try turning off “Featured only”.",
    emptyDetail: "Select a sample on the left to read the note.",
    byline: "Macro Desk · research learning sample",
    featuredTag: "Featured",
    statNotes: "Samples",
    statFeatured: "Featured",
    statGenres: "Genres",
    statRegions: "Regions",
    loadFail: (m) => `Failed to load: ${m}`,
  },
};

const state = {
  lang: localStorage.getItem("macro-desk-lang") || "zh",
  reportsZh: [],
  reportsEn: [],
  statsZh: null,
  statsEn: null,
  selectedId: null,
};

const $ = (id) => document.getElementById(id);
const t = () => I18N[state.lang];

function reports() {
  return state.lang === "en" ? state.reportsEn : state.reportsZh;
}
function stats() {
  return state.lang === "en" ? state.statsEn : state.statsZh;
}

function mdLite(md) {
  const lines = (md || "").split("\n");
  let html = "";
  let inUl = false;
  const closeUl = () => {
    if (inUl) {
      html += "</ul>";
      inUl = false;
    }
  };
  for (const raw of lines) {
    const line = raw.trimEnd();
    if (!line.trim()) {
      closeUl();
      continue;
    }
    if (line.startsWith("## ")) {
      closeUl();
      html += `<h3>${escapeHtml(line.slice(3))}</h3>`;
      continue;
    }
    if (line.startsWith("- ")) {
      if (!inUl) {
        html += "<ul>";
        inUl = true;
      }
      html += `<li>${escapeHtml(line.slice(2))}</li>`;
      continue;
    }
    if (line.startsWith("---") || (line.startsWith("*") && line.endsWith("*"))) {
      closeUl();
      continue;
    }
    closeUl();
    html += `<p class="lead">${escapeHtml(line)}</p>`;
  }
  closeUl();
  return html;
}

function escapeHtml(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function applyUi() {
  const ui = t();
  document.documentElement.lang = state.lang === "en" ? "en" : "zh-CN";
  document.title = ui.docTitle;
  $("ui-title").textContent = ui.title;
  $("ui-lede").innerHTML = ui.lede;
  $("ui-browse").textContent = ui.browse;
  $("ui-skill").textContent = ui.skill;
  $("ui-search-label").textContent = ui.search;
  $("q").placeholder = ui.searchPh;
  $("ui-genre-label").textContent = ui.genre;
  $("ui-region-label").textContent = ui.region;
  $("ui-featured").textContent = ui.featured;
  $("langZh").classList.toggle("active", state.lang === "zh");
  $("langEn").classList.toggle("active", state.lang === "en");
}

function fillSelect(el, values, allLabel) {
  const cur = el.value;
  el.innerHTML = "";
  const opt0 = document.createElement("option");
  opt0.value = "";
  opt0.textContent = allLabel;
  el.appendChild(opt0);
  [...values].sort((a, b) => String(a).localeCompare(String(b))).forEach((v) => {
    const opt = document.createElement("option");
    opt.value = v;
    opt.textContent = v;
    el.appendChild(opt);
  });
  el.value = [...el.options].some((o) => o.value === cur) ? cur : "";
}

function filtered() {
  const q = $("q").value.trim().toLowerCase();
  const genre = $("genre").value;
  const region = $("region").value;
  const featuredOnly = $("featuredOnly").checked;
  return reports().filter((r) => {
    if (featuredOnly && !r.featured) return false;
    if (genre && r.genre !== genre) return false;
    if (region && r.region !== region) return false;
    if (!q) return true;
    const blob = `${r.title} ${r.indicator} ${r.theme} ${r.summary}`.toLowerCase();
    return blob.includes(q);
  });
}

function renderList() {
  const ui = t();
  const rows = filtered();
  $("countHint").textContent = ui.count(rows.length);
  const list = $("list");
  list.innerHTML = "";
  if (!rows.length) {
    list.innerHTML = `<li class="card" style="cursor:default">${escapeHtml(ui.emptyList)}</li>`;
    $("detail").className = "detail empty";
    $("detail").innerHTML = `<p>${escapeHtml(ui.emptyDetail)}</p>`;
    return;
  }
  if (!state.selectedId || !rows.some((r) => r.id === state.selectedId)) {
    state.selectedId = rows[0].id;
  }
  rows.forEach((r) => {
    const li = document.createElement("li");
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "card" + (r.id === state.selectedId ? " active" : "");
    btn.innerHTML = `
      <div class="meta">
        <span class="tag accent">${escapeHtml(r.genre)}</span>
        <span class="tag">${escapeHtml(r.region)} · ${escapeHtml(r.indicator)}</span>
        ${r.featured ? `<span class="tag warn">${escapeHtml(ui.featuredTag)}</span>` : ""}
      </div>
      <h3>${escapeHtml(r.title)}</h3>
      <p>${escapeHtml(r.summary)}</p>
    `;
    btn.addEventListener("click", () => {
      state.selectedId = r.id;
      renderList();
    });
    li.appendChild(btn);
    list.appendChild(li);
  });
  renderDetail();
}

function renderDetail() {
  const ui = t();
  const r = reports().find((x) => x.id === state.selectedId);
  const box = $("detail");
  if (!r) {
    box.className = "detail empty";
    box.innerHTML = `<p>${escapeHtml(ui.emptyDetail)}</p>`;
    return;
  }
  box.className = "detail";
  box.innerHTML = `
    <div class="meta" style="margin-bottom:0.7rem">
      <span class="tag accent">${escapeHtml(r.genre)}</span>
      <span class="tag">${escapeHtml(r.publish_date || r.data_ym)}</span>
    </div>
    <h2>${escapeHtml(r.title)}</h2>
    <p class="byline">${escapeHtml(ui.byline)}</p>
    ${mdLite(r.body_md)}
  `;
}

function renderStats() {
  const ui = t();
  const s = stats() || {};
  $("stats").innerHTML = `
    <div><dt>${escapeHtml(ui.statNotes)}</dt><dd>${s.showcase_notes ?? "—"}</dd></div>
    <div><dt>${escapeHtml(ui.statFeatured)}</dt><dd>${s.featured_notes ?? "—"}</dd></div>
    <div><dt>${escapeHtml(ui.statGenres)}</dt><dd>${Object.keys(s.by_genre || {}).length || "—"}</dd></div>
    <div><dt>${escapeHtml(ui.statRegions)}</dt><dd>${Object.keys(s.by_region || {}).length || "—"}</dd></div>
  `;
  $("disclaimer").textContent = s.disclaimer || "";
}

function refreshSelects() {
  const ui = t();
  const rs = reports();
  fillSelect($("genre"), new Set(rs.map((r) => r.genre)), ui.genreAll);
  fillSelect($("region"), new Set(rs.map((r) => r.region)), ui.regionAll);
}

function setLang(lang) {
  state.lang = lang;
  localStorage.setItem("macro-desk-lang", lang);
  applyUi();
  refreshSelects();
  renderStats();
  renderList();
}

async function boot() {
  applyUi();
  const [reportsZh, statsZh, reportsEn, statsEn] = await Promise.all([
    fetch("./data/reports.json").then((r) => r.json()),
    fetch("./data/stats.json").then((r) => r.json()),
    fetch("./data/reports.en.json").then((r) => r.json()),
    fetch("./data/stats.en.json").then((r) => r.json()),
  ]);
  state.reportsZh = reportsZh;
  state.statsZh = statsZh;
  state.reportsEn = reportsEn;
  state.statsEn = statsEn;

  $("langZh").addEventListener("click", () => setLang("zh"));
  $("langEn").addEventListener("click", () => setLang("en"));
  ["q", "genre", "region", "featuredOnly"].forEach((id) => {
    $(id).addEventListener("input", renderList);
    $(id).addEventListener("change", renderList);
  });

  refreshSelects();
  renderStats();
  renderList();
}

boot().catch((err) => {
  $("list").innerHTML = `<li class="card">${escapeHtml(t().loadFail(err.message))}</li>`;
});

/* Macro Desk Showcase */

const state = {
  reports: [],
  stats: null,
  selectedId: null,
};

const $ = (id) => document.getElementById(id);

function mdLite(md) {
  const lines = md.split("\n");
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
    if (line.startsWith("---")) {
      closeUl();
      continue;
    }
    if (line.startsWith("*") && line.endsWith("*")) {
      closeUl();
      html += `<p class="byline">${escapeHtml(line.replace(/^\*|\*$/g, ""))}</p>`;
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

function fillSelect(el, values) {
  const cur = el.value;
  const keep = el.querySelector("option").outerHTML;
  el.innerHTML = keep;
  [...values].sort().forEach((v) => {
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
  const mergedOnly = $("mergedOnly").checked;
  return state.reports.filter((r) => {
    if (mergedOnly && !r.merged) return false;
    if (genre && r.genre !== genre) return false;
    if (region && r.region !== region) return false;
    if (!q) return true;
    const blob = `${r.title} ${r.indicator} ${r.theme} ${r.summary}`.toLowerCase();
    return blob.includes(q);
  });
}

function renderList() {
  const rows = filtered();
  $("countHint").textContent = `当前 ${rows.length} 篇`;
  const list = $("list");
  list.innerHTML = "";
  if (!rows.length) {
    list.innerHTML = `<li class="card" style="cursor:default">没有匹配样本。可取消「仅看多源综合稿」。</li>`;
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
        ${r.merged ? `<span class="tag warn">综合 ${r.source_count} 家</span>` : `<span class="tag">整理稿</span>`}
      </div>
      <h3>${escapeHtml(r.title)}</h3>
      <p>${escapeHtml(r.summary)}</p>
    `;
    btn.addEventListener("click", () => {
      state.selectedId = r.id;
      renderList();
      renderDetail();
    });
    li.appendChild(btn);
    list.appendChild(li);
  });
  renderDetail();
}

function renderDetail() {
  const r = state.reports.find((x) => x.id === state.selectedId);
  const box = $("detail");
  if (!r) {
    box.className = "detail empty";
    box.innerHTML = "<p>选择一篇样本查看改写正文。</p>";
    return;
  }
  box.className = "detail";
  const sources = (r.source_titles || [])
    .map(
      (s) =>
        `<li>${escapeHtml(s.org)} · ${escapeHtml(s.date)} · ${escapeHtml(s.title)}</li>`
    )
    .join("");
  box.innerHTML = `
    <div class="meta" style="margin-bottom:0.7rem">
      <span class="tag accent">${escapeHtml(r.genre)}</span>
      <span class="tag">${escapeHtml(r.publish_date || r.data_ym)}</span>
      <span class="tag">主骨架：${escapeHtml(r.primary_source)}</span>
    </div>
    <h2>${escapeHtml(r.title)}</h2>
    <p class="byline">Macro Desk 改写稿 · 学习展示 · 非投资建议</p>
    ${mdLite(r.body_md)}
    <div class="source-list">
      <strong>参考来源标题（改写前）</strong>
      <ul>${sources}</ul>
    </div>
  `;
}

function renderStats() {
  const s = state.stats || {};
  $("stats").innerHTML = `
    <div><dt>可用原文摘要</dt><dd>${s.source_rows ?? "—"}</dd></div>
    <div><dt>展示样本</dt><dd>${s.showcase_notes ?? "—"}</dd></div>
    <div><dt>多源综合稿</dt><dd>${s.merged_notes ?? "—"}</dd></div>
    <div><dt>体裁类别</dt><dd>${Object.keys(s.by_genre || {}).length || "—"}</dd></div>
  `;
  $("disclaimer").textContent = s.disclaimer || "";
}

async function boot() {
  const [reports, stats] = await Promise.all([
    fetch("./data/reports.json").then((r) => r.json()),
    fetch("./data/stats.json").then((r) => r.json()),
  ]);
  state.reports = reports;
  state.stats = stats;
  fillSelect($("genre"), new Set(reports.map((r) => r.genre)));
  fillSelect($("region"), new Set(reports.map((r) => r.region)));
  renderStats();
  ["q", "genre", "region", "mergedOnly"].forEach((id) => {
    $(id).addEventListener("input", renderList);
    $(id).addEventListener("change", renderList);
  });
  renderList();
}

boot().catch((err) => {
  $("list").innerHTML = `<li class="card">加载失败：${escapeHtml(err.message)}</li>`;
});

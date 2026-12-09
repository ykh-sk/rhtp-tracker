// BD data layers: private lists overlaid on the Atlas for signed-in team members only.
//   jami  — JAMI's tracked competitor customers
//   annie — Annie's PfH target health-system list, with named contacts
// The lists live only in the database (this repository is public) and come from the password-gated
// /api/bd/layers route. Signed out, none of this code shows anything: no pins, chips, search keyword or panel.
//
// An item either points at an existing Atlas entry ("bdKey", the same key the Outreach tab uses) or stands on
// its own ("key"), in which case it becomes a "BD list only" entry with its own pin when it has lat/lon.

const BD_LAYER_META = {
  jami: {
    label: "JAMI", title: "JAMI · competitor customer", color: "#d1495b", ringPad: 3,
    blurb: "competitor customers tracked by JAMI",
    fields: [["Type", "type"], ["Region", "region"], ["Hospitals / clinics", "hospitals"], ["Beds / providers", "beds"], ["Headquarters", "hq"], ["Notes", "notes"]],
  },
  annie: {
    label: "Annie", title: "Annie · PfH target list", color: "#1f8a8a", ringPad: 6,
    blurb: "PfH target systems from Annie's list, with contacts",
    fields: [["State", "state"], ["Org type", "orgType"], ["Staffed beds", "beds"], ["Hospitals", "hospitals"], ["Annual revenue", "revenue"], ["Multi-clinic", "multiClinic"], ["Affiliation", "affiliation"], ["Website", "website"], ["Notes", "notes"], ["Listed as", "displayName"], ["PfH Targets row", "pfhTarget"]],
  },
};
const BD_LAYER_ORDER = Object.keys(BD_LAYER_META);

let BD_LAYERS = {}; // layer key -> { source, updated_at, items, byKey: { systemKey -> item } }

BD_TYPES.layer = { label: "BD list only", hint: "Only on a private BD list (JAMI / Annie) — not in the curated, profile or AHRQ data" };

async function loadLayers() {
  clearLayers();
  const r = await bdFetch("/api/bd/layers");
  if (r.status === 401) { BD_AUTH.authed = false; return; }
  if (!r.ok || !Array.isArray(r.data)) return;
  const byKey = {};
  SYSTEMS_UNIFIED.forEach(s => { byKey[s.key] = s; });
  r.data.forEach(layer => {
    if (!BD_LAYER_META[layer.key]) return;
    const L = { source: layer.source || BD_LAYER_META[layer.key].label, updated_at: layer.updated_at, items: layer.items || [], byKey: {} };
    L.items.forEach(it => {
      let sys = it.bdKey ? byKey[it.bdKey] : null;
      if (!sys && it.key) {
        sys = byKey[it.key] || layerOnlySystem(it, layer.key);
        if (!byKey[sys.key]) { SYSTEMS_UNIFIED.push(sys); byKey[sys.key] = sys; }
      }
      if (sys) L.byKey[sys.key] = it;
    });
    BD_LAYERS[layer.key] = L;
  });
}

function clearLayers() {
  BD_LAYERS = {};
  if (SYSTEMS_UNIFIED.some(s => s.layerOnly)) SYSTEMS_UNIFIED = SYSTEMS_UNIFIED.filter(s => !s.layerOnly);
  if (hsFilters.source === "layer") hsFilters.source = "all";
}

function layerOnlySystem(it, layerKey) {
  const abbr = it.stateAbbr || it.state || "";
  const state = STATE_ABBR[abbr] || abbr;
  const hasPos = Number.isFinite(it.lat) && Number.isFinite(it.lon);
  // A small fixed offset keeps a list-only pin from sitting exactly on a system HQ'd in the same city.
  const sys = {
    key: it.key, name: it.name, op: null, profile: null, ahrq: null,
    state, city: (it.hq || "").split(",")[0], lat: hasPos ? it.lat : null, lon: hasPos ? it.lon : null,
    plotLat: hasPos ? it.lat + 0.03 : null, plotLon: hasPos ? it.lon - 0.04 : null,
    category: null, tags: [], layerOnly: layerKey, partOf: null, ahrqMatch: null,
  };
  sys.type = "layer";
  sys.rhtp = rhtpSignal(state);
  sys.rhtpBucket = rhtpBucket(sys.rhtp);
  return sys;
}

function layerMemberships(sys) {
  return BD_LAYER_ORDER.filter(k => BD_LAYERS[k] && BD_LAYERS[k].byKey[sys.key]).map(k => [k, BD_LAYERS[k].byKey[sys.key]]);
}

// Search box: "jami" or "annie" (optionally followed by more words) lists that layer's systems.
function layerFromQuery(q) {
  if (!BD_AUTH.authed) return null;
  const m = /^([a-z]+)\b\s*(.*)$/.exec(q || "");
  return m && BD_LAYERS[m[1]] ? { key: m[1], rest: m[2] } : null;
}

// When the search names a layer that has no data yet, say so instead of a bare "no match".
function emptyLayerHint(q) {
  const m = /^([a-z]+)\b/.exec(q || "");
  if (!m || !BD_LAYER_META[m[1]] || BD_LAYERS[m[1]]) return "";
  const label = BD_LAYER_META[m[1]].label;
  return BD_AUTH.authed
    ? `The ${label} list hasn't been imported yet: Outreach tab → Data layers → Import JSON.`
    : `${label} is a private list: sign in (Team sign-in) to search it.`;
}

function systemMatchesSearch(sys, q) {
  const lq = layerFromQuery(q);
  if (lq) {
    const it = BD_LAYERS[lq.key].byKey[sys.key];
    if (!it) return false;
    return !lq.rest || (sys.name + " " + sys.city + " " + (it.name || "")).toLowerCase().includes(lq.rest);
  }
  return (sys.name + " " + sys.city).toLowerCase().includes(q);
}

function layerChipsHtml(sys) {
  if (!BD_AUTH.authed) return "";
  return layerMemberships(sys).map(([k]) => {
    const m = BD_LAYER_META[k];
    return `<span class="bd-chip bd-chip-layer" style="--chip:${m.color}" title="${escAttr(m.title)}">${esc(m.label)}</span>`;
  }).join("");
}

function safeHttpsUrl(site) {
  let s = String(site || "").trim();
  if (!s) return "";
  if (!/^https?:\/\//i.test(s)) s = "https://" + s;
  return /^https:\/\//i.test(s) ? s : "";
}

function layerBoxesHtml(sys, compact) {
  if (!BD_AUTH.authed) return "";
  return layerMemberships(sys).map(([k, it]) => {
    const m = BD_LAYER_META[k];
    const rows = m.fields.map(([label, f]) => {
      const v = it[f];
      if (v == null || v === "" || (f === "displayName" && v === it.name)) return "";
      if (f === "website") {
        const u = safeHttpsUrl(v);
        return `<dt>${label}</dt><dd>${u ? `<a href="${escAttr(u)}" target="_blank" rel="noopener">${esc(v)}</a>` : esc(v)}</dd>`;
      }
      return `<dt>${label}</dt><dd>${esc(v)}</dd>`;
    }).join("");
    const fit = it.conditionFit && typeof it.conditionFit === "object"
      ? `<dt>Condition fit</dt><dd>${Object.keys(it.conditionFit).map(c => `${esc(c)}: ${esc(it.conditionFit[c])}`).join("<br>")}</dd>` : "";
    const contacts = Array.isArray(it.contacts) && it.contacts.length ? `
      <details class="bd-layer-contacts"${compact ? "" : " open"}>
        <summary>Contacts (${it.contacts.length})</summary>
        ${it.contacts.map(c => `
          <div class="bd-layer-contact">
            <strong>${esc(c.name)}</strong>${c.verified === "Y" ? ` <span class="bd-sub">· verified</span>` : ""}
            <div class="bd-sub">${esc(c.role || "")}${c.state ? ` · ${esc(c.state)}` : ""}</div>
            ${c.responsibilities ? `<div class="bd-layer-resp">${esc(c.responsibilities)}</div>` : ""}
            ${c.notes ? `<div class="bd-layer-resp"><em>${esc(c.notes)}</em></div>` : ""}
          </div>`).join("")}
      </details>` : "";
    const loc = it.approxLocation ? " · pin is state-level (no city in the source)" : "";
    return `
      <div class="bd-layer-box" style="--chip:${m.color}">
        <div class="bd-layer-title">${esc(m.title)}</div>
        <dl>${rows}${fit}</dl>
        ${contacts}
        <div class="bd-sub">Source: ${esc(BD_LAYERS[k].source)}${loc} · private (signed-in team only)</div>
      </div>`;
  }).join("");
}

// Outreach tab: what each layer holds and a way to replace it from a JSON file.
function renderLayersPanel() {
  const el = document.getElementById("bd-layers-panel");
  if (!el) return;
  el.innerHTML = `
    <details class="bd-state-notes">
      <summary>Data layers (JAMI, Annie)</summary>
      <p class="cal-caption">Type a layer's name in the map's search box (for example <strong>jami</strong> or <strong>annie covenant</strong>) to list it. Pins on the map get a colored ring. Importing a file replaces that whole layer for everyone signed in.</p>
      ${BD_LAYER_ORDER.map(k => {
        const m = BD_LAYER_META[k], L = BD_LAYERS[k];
        const when = L ? new Date(L.updated_at).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" }) : "";
        return `
          <div class="bd-layer-row" style="--chip:${m.color}">
            <span class="bd-chip bd-chip-layer" style="--chip:${m.color}">${esc(m.label)}</span>
            <span>${L ? `${L.items.length} entries · ${esc(L.source)} · updated ${esc(when)}` : "Not loaded yet"}</span>
            <label class="hs-compare-btn bd-layer-import">Import JSON…<input type="file" accept="application/json,.json" data-bd-layer-file="${k}" hidden></label>
            <span class="bd-save-note" id="bd-layer-msg-${k}"></span>
          </div>`;
      }).join("")}
      <p class="cal-caption">File format: <code>{"source": "...", "items": [{"name": "...", "bdKey": "&lt;Atlas key&gt;"} | {"name": "...", "key": "${"&lt;layer&gt;"}-&lt;slug&gt;", "lat": 0, "lon": 0, "stateAbbr": "TN"}, ...]}</code>. Any other fields on an item are shown in its box.</p>
    </details>`;
}

async function importLayerFile(layerKey, file) {
  const msg = document.getElementById(`bd-layer-msg-${layerKey}`);
  const say = t => { if (msg) msg.textContent = t; };
  let doc;
  try { doc = JSON.parse(await file.text()); } catch { say("That file isn't valid JSON."); return; }
  const count = doc && Array.isArray(doc.items) ? doc.items.length : 0;
  if (!window.confirm(`Replace the ${BD_LAYER_META[layerKey].label} layer with ${count} entries from ${file.name}?`)) { say(""); return; }
  say("Importing…");
  const r = await bdFetch(`/api/bd/layers/${layerKey}`, { method: "PUT", body: JSON.stringify(doc) });
  if (!r.ok) { say((r.data && r.data.error) || `Import failed (${r.status}).`); return; }
  await loadLayers();
  syncHsControls();
  refreshHsAll(true);
  renderLayersPanel();
  const m2 = document.getElementById(`bd-layer-msg-${layerKey}`);
  if (m2) m2.textContent = `Imported ${r.data.count} entries.`;
}

document.addEventListener("change", e => {
  const input = e.target.closest("[data-bd-layer-file]");
  if (input && input.files && input.files[0]) {
    importLayerFile(input.dataset.bdLayerFile, input.files[0]);
    input.value = "";
  }
});

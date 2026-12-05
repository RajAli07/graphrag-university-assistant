import os

os.makedirs('frontend/templates', exist_ok=True)

ARROW = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>'

def navbar(active):
    def cls(name): return 'nav-link active' if active == name else 'nav-link'
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar">
  <div class="topbar-inner">
    <span>Established under Galgotias University Uttar Pradesh Act No. 14 of 2011</span>
    <span class="topbar-right">Greater Noida, Uttar Pradesh</span>
  </div>
</div>
<header class="navbar">
  <div class="nav-container">
    <a href="/" class="brand-group" aria-label="Galgotias University - Home">
      <img src="/static/assets/gu-logo.png" alt="Galgotias University" class="brand-logo" onerror="this.onerror=null;this.src='/static/assets/gu-crest.svg';this.classList.add('is-crest')">
      <span class="brand-divider"></span>
      <span class="brand-meta">
        <span class="brand-title">GraphRAG Academic Intelligence Portal</span>
        <span class="brand-subtitle">School of Computing Science &amp; Engineering (AI)</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-label="Toggle navigation" aria-expanded="false" onclick="var n=document.getElementById('navLinks');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <nav id="navLinks" class="nav-links" aria-label="Primary">
      <a href="/" class="{cls('home')}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
        Overview
      </a>
      <a href="/assistant" class="{cls('assistant')}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
        Policy Assistant
      </a>
      <a href="/explorer" class="{cls('explorer')}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
        Course Graph
      </a>
      <a href="/faculty" class="{cls('faculty')}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>
        Faculty Directory
      </a>
    </nav>
  </div>
</header>'''

footer = '''<footer class="footer">
  <div class="footer-inner">
    <div>
      <div class="footer-line">Galgotias University • School of Computing Science &amp; Engineering (AI)</div>
      <div class="footer-note">Established under Galgotias University Uttar Pradesh Act No. 14 of 2011</div>
    </div>
    <div class="footer-line">Engineered by Raj Ali • Hybrid NetworkX + ChromaDB Architecture</div>
  </div>
</footer>'''

HEAD = '''<meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#A01C2C">
  <link rel="icon" href="/static/assets/gu-crest.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/static/css/institutional.css">'''

HELPERS = r'''function esc(v) {
  return String(v == null ? '' : v).replace(/[&<>"']/g, function (ch) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch];
  });
}

function initials(name) {
  const parts = String(name || '').replace(/^(dr|prof|mr|mrs|ms)\.?\s+/i, '').split(/\s+/).filter(Boolean);
  return ((parts[0] || '?')[0] + (parts.length > 1 ? parts[parts.length - 1][0] : '')).toUpperCase();
}

function codeLink(code) {
  return '<a class="code-chip mono" href="/explorer?code=' + encodeURIComponent(code) + '">' + esc(code) + '</a>';
}'''

# 1. index.html
index_html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  __HEAD__
  <title>Overview | Galgotias University GraphRAG Portal</title>
</head>
<body>
__NAVBAR__
<main id="main" class="main-wrapper">

  <section class="home-hero">
    <div class="hero-media" role="img" aria-label="Galgotias University academic building"></div>
    <div class="hero-content">
      <span class="eyebrow">Galgotias University • Academic Intelligence</span>
      <h1>Academic answers, <em>grounded</em> in university policy.</h1>
      <p>Query ordinances, amendment circulars, prerequisites and faculty in plain language. Every answer is traced back to a verified clause or a node in the course knowledge graph.</p>
      <div class="hero-actions">
        <a href="/assistant" class="btn-gold">Open Policy Assistant __ARROW__</a>
        <a href="/explorer" class="btn-ghost">Explore Course Graph</a>
      </div>
    </div>
  </section>

  <div class="stats-grid">
    <div class="stat-card rise">
      <div>
        <div class="stat-label">Indexed Courses</div>
        <div class="stat-value">287</div>
        <div class="stat-meta">B.Tech CSE (AI) Semesters 3–8</div>
      </div>
      <div class="stat-icon">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
      </div>
    </div>
    <div class="stat-card rise">
      <div>
        <div class="stat-label">Faculty Members</div>
        <div class="stat-value">55</div>
        <div class="stat-meta">Verified Department Profiles</div>
      </div>
      <div class="stat-icon">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg>
      </div>
    </div>
    <div class="stat-card rise">
      <div>
        <div class="stat-label">Knowledge Graph</div>
        <div class="stat-value">397 / 766</div>
        <div class="stat-meta">Active Nodes &amp; Directed Edges</div>
      </div>
      <div class="stat-icon">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
      </div>
    </div>
    <div class="stat-card rise">
      <div>
        <div class="stat-label">Policy Corpus</div>
        <div class="stat-value">REV-03 + 20</div>
        <div class="stat-meta">Master Ordinance &amp; Circulars</div>
      </div>
      <div class="stat-icon">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="section-head">
      <span class="eyebrow on-light">Portal Modules</span>
      <h2>Everything the curriculum knows, in one place</h2>
      <p>Three tools built on one hybrid graph and vector index of Galgotias University academic data.</p>
    </div>
    <div class="feature-grid">
      <div class="feature-card">
        <span class="badge badge-crimson">Multi-Hop Reasoning</span>
        <h3>Academic Policy &amp; Ordinance Assistant</h3>
        <p>Query attendance mandates, hackathon exemptions, backlog promotion rules, and credit thresholds with automatic amendment override detection.</p>
        <a href="/assistant" class="btn-primary">Open Policy Assistant</a>
      </div>
      <div class="feature-card">
        <span class="badge badge-slate">Curriculum Topology</span>
        <h3>Course &amp; Prerequisite Dependency Explorer</h3>
        <p>Inspect exact prerequisite chains, unlocked advanced electives, and assigned faculty instructors for any course code in the catalog.</p>
        <a href="/explorer" class="btn-outline">Explore Course Graph</a>
      </div>
      <div class="feature-card">
        <span class="badge badge-gold">Verified Profiles</span>
        <h3>Faculty &amp; Research Directory</h3>
        <p>Search department profiles by name, research specialization or academic department, along with the courses each member teaches.</p>
        <a href="/faculty" class="btn-outline">Browse Faculty</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="how-grid">
      <div class="photo-frame">
        <img src="/static/assets/library-atrium.png" alt="Students at Galgotias University" onerror="this.style.display='none'">
        <span class="photo-caption">Built for the students of Galgotias University</span>
      </div>
      <div>
        <div class="section-head" style="margin-bottom:1.25rem;">
          <span class="eyebrow on-light">How It Works</span>
          <h2>From a plain question to a verified answer</h2>
        </div>
        <ol class="steps">
          <li class="step">
            <span class="step-num">1</span>
            <div><strong>Ask in plain language</strong><p>Type any question about ordinances, circulars, attendance, credits or a course code.</p></div>
          </li>
          <li class="step">
            <span class="step-num">2</span>
            <div><strong>Hybrid retrieval</strong><p>ChromaDB finds the closest policy clauses while NetworkX walks prerequisite and faculty edges.</p></div>
          </li>
          <li class="step">
            <span class="step-num">3</span>
            <div><strong>Verified, cited result</strong><p>Citations and clauses are returned together, and amendment overrides are flagged automatically.</p></div>
          </li>
        </ol>
      </div>
    </div>
  </section>

</main>
__FOOTER__
</body>
</html>'''
index_html = index_html.replace('__HEAD__', HEAD).replace('__NAVBAR__', navbar('home')).replace('__FOOTER__', footer).replace('__ARROW__', ARROW)

# 2. assistant.html
assistant_html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  __HEAD__
  <title>Policy Assistant | Galgotias University GraphRAG</title>
</head>
<body>
__NAVBAR__
<section class="page-hero">
  <div class="page-hero-inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Overview</a><span>/</span><span>Policy Assistant</span></nav>
    <h1>Academic Policy &amp; GraphRAG Assistant</h1>
    <p>Ask natural language questions across University Ordinances, Amendment Circulars, and Course Prerequisites.</p>
  </div>
</section>

<main id="main" class="main-wrapper">
  <div class="workspace-grid overlap">
    <div class="card card-elevated">
      <label for="queryInput" class="field-label">Enter Academic Query</label>
      <div class="search-row">
        <div class="search-field">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          <input id="queryInput" type="text" class="input-field" autocomplete="off" placeholder="e.g., What are the prerequisites for CSAI501 and attendance rules?">
        </div>
        <button id="askBtn" onclick="runQuery()" class="btn-primary">Retrieve</button>
      </div>
      <div class="sample-chips">
        <button class="chip" onclick="setSample('What are the prerequisites for CSAI501 and does a hackathon give attendance relaxation?')">CSAI501 + Hackathon Attendance</button>
        <button class="chip" onclick="setSample('What is the minimum attendance mandate and medical appeal rule?')">Attendance &amp; Medical Appeal</button>
        <button class="chip" onclick="setSample('What are the credit requirements and prerequisites for CSAI602?')">CSAI602 Prerequisites</button>
      </div>

      <div id="errorBox" class="alert-error" style="display:none;" role="alert"></div>

      <div id="emptyState" class="empty-state">
        <div class="empty-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/></svg>
        </div>
        <strong>Your verified answer will appear here</strong>
        <p>Pick a sample above or type your own question to retrieve ordinance clauses and graph evidence.</p>
      </div>

      <div id="answerContainer" style="margin-top:1.5rem; display:none;" aria-live="polite">
        <div id="overrideBox" class="override-banner" style="display:none;"></div>
        <div class="result-head"><h3>Verified Citations</h3></div>
        <div id="citationsList" class="chip-row" style="margin-bottom:1.5rem;"></div>

        <div class="result-head">
          <h3>Retrieved Ordinance &amp; Circular Clauses</h3>
          <span id="clauseCount" class="badge badge-slate"></span>
        </div>
        <div id="clausesList"></div>
      </div>
    </div>

    <div class="card card-elevated sticky-col">
      <div class="between mb">
        <h2 class="panel-title">Knowledge Graph Subgraph Trace</h2>
        <span class="badge badge-crimson mono">NetworkX MultiDiGraph</span>
      </div>
      <div id="graphTraceContainer" class="muted small">
        Submit a query containing a course code (such as <span class="mono">CSAI501</span>) or policy term to inspect live multi-hop graph edges and faculty assignments.
      </div>
    </div>
  </div>
</main>
__FOOTER__
<script>
__HELPERS__

const WARN_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>';

function setSample(text) {
  document.getElementById('queryInput').value = text;
  runQuery();
}

async function runQuery() {
  const query = document.getElementById('queryInput').value.trim();
  if (!query) return;
  const btn = document.getElementById('askBtn');
  const container = document.getElementById('answerContainer');
  const errorBox = document.getElementById('errorBox');
  errorBox.style.display = 'none';
  btn.textContent = 'Searching...';
  btn.disabled = true;
  btn.classList.add('is-busy');
  container.classList.add('is-loading');

  try {
    const res = await fetch('/api/v1/query', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: query, top_k: 5 })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(typeof data.detail === 'string' ? data.detail : 'HTTP ' + res.status);

    document.getElementById('emptyState').style.display = 'none';
    container.style.display = 'block';

    const overrideBox = document.getElementById('overrideBox');
    const conflicts = data.policy_conflict_resolution || [];
    if (conflicts.length > 0) {
      overrideBox.style.display = 'block';
      overrideBox.innerHTML = '<div class="banner-inner">' + WARN_ICON + '<div><strong>Amendment override detected</strong><br>' + esc(conflicts.join(' ')) + '</div></div>';
    } else {
      overrideBox.style.display = 'none';
    }

    const cites = data.verified_citations || [];
    document.getElementById('citationsList').innerHTML = cites.length
      ? cites.map(c => `<span class="badge badge-crimson mono">${esc(c)}</span>`).join('')
      : '<span class="muted small">No explicit citations returned.</span>';

    const clauses = data.semantic_vector_results || [];
    document.getElementById('clauseCount').textContent = clauses.length + ' retrieved';
    document.getElementById('clausesList').innerHTML = clauses.map(item => {
      const meta = item.metadata || {};
      const score = Number(item.similarity_score) || 0;
      const pct = Math.max(0, Math.min(100, score * 100));
      return `
        <div class="evidence-item rise">
          <div class="evidence-head">
            <span class="mono doc-id">${esc(meta.doc_id)}</span>
            <span class="badge badge-slate">Relevance: ${(score * 100).toFixed(1)}%</span>
          </div>
          <div class="evidence-body">${esc(item.content)}</div>
          <div class="meter"><span style="width:${pct.toFixed(1)}%"></span></div>
        </div>`;
    }).join('');

    const graphDiv = document.getElementById('graphTraceContainer');
    const traces = data.graph_traversal_results || [];
    if (traces.length > 0) {
      graphDiv.innerHTML = traces.map(g => {
        const c = g.course || {};
        const pre = g.direct_prerequisites || [];
        const ins = g.instructors || [];
        const unl = g.unlocks_advanced_courses || [];
        return `
          <div class="trace-card rise">
            <div class="trace-title">${esc(c.course_code)}: ${esc(c.title)}</div>
            <div class="trace-meta">${esc(c.department)} • Semester ${esc(c.semester)} • ${esc(c.credits)} Credits</div>
            <div class="kv">
              <div class="kv-label">Prerequisites</div>
              <div class="chip-row">${pre.length ? pre.map(codeLink).join('') : '<span class="muted small">None</span>'}</div>
            </div>
            <div class="kv">
              <div class="kv-label">Assigned Instructors</div>
              ${ins.length ? ins.map(i => `
                <div class="person">
                  <span class="avatar">${esc(initials(i.name))}</span>
                  <div><strong>${esc(i.name)}</strong><div class="muted small">${esc(i.designation)}</div></div>
                </div>`).join('') : '<span class="muted small">Department Pool</span>'}
            </div>
            <div class="kv">
              <div class="kv-label">Unlocks Courses</div>
              <div class="chip-row">${unl.length ? unl.map(codeLink).join('') : '<span class="muted small">Terminal Elective</span>'}</div>
            </div>
          </div>`;
      }).join('');
    } else {
      graphDiv.innerHTML = '<p>No explicit course code nodes matched in this query. Semantic policy search was used.</p>';
    }
  } catch (err) {
    errorBox.textContent = 'Error querying backend: ' + err.message;
    errorBox.style.display = 'block';
  } finally {
    btn.textContent = 'Retrieve';
    btn.disabled = false;
    btn.classList.remove('is-busy');
    container.classList.remove('is-loading');
  }
}

document.getElementById('queryInput').addEventListener('keydown', function (e) {
  if (e.key === 'Enter') runQuery();
});
</script>
</body>
</html>'''
assistant_html = assistant_html.replace('__HEAD__', HEAD).replace('__NAVBAR__', navbar('assistant')).replace('__FOOTER__', footer).replace('__HELPERS__', HELPERS)

# 3. explorer.html
explorer_html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  __HEAD__
  <title>Course Graph Explorer | Galgotias University</title>
</head>
<body>
__NAVBAR__
<section class="page-hero" style="--hero-img: url('/static/assets/campus-building.png'); --hero-pos: center 33%;">
  <div class="page-hero-inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Overview</a><span>/</span><span>Course Graph</span></nav>
    <h1>Course &amp; Prerequisite Graph Explorer</h1>
    <p>Inspect multi-hop prerequisite chains, credit weights, and faculty assignments for any university course code.</p>
  </div>
</section>

<main id="main" class="main-wrapper">
  <div class="card card-elevated overlap" style="margin-bottom:1.5rem;">
    <label for="courseCodeInput" class="field-label">Course Code</label>
    <div class="search-row" style="max-width:600px;">
      <input id="courseCodeInput" type="text" class="input-field mono" value="CSAI501" placeholder="Enter Course Code (e.g. CSAI501, CSAI401)" autocomplete="off">
      <button onclick="lookupCourse()" class="btn-primary">Inspect Node</button>
    </div>
    <div class="chip-row" style="margin-top:.85rem;">
      <button class="btn-outline mono" onclick="quickLookup('CSAI301')">CSAI301</button>
      <button class="btn-outline mono" onclick="quickLookup('CSAI402')">CSAI402</button>
      <button class="btn-outline mono" onclick="quickLookup('CSAI501')">CSAI501</button>
      <button class="btn-outline mono" onclick="quickLookup('CSAI602')">CSAI602</button>
    </div>
  </div>

  <div id="courseResult" aria-live="polite"></div>
</main>
__FOOTER__
<script>
__HELPERS__

function quickLookup(code) {
  document.getElementById('courseCodeInput').value = code;
  lookupCourse();
}

async function lookupCourse() {
  const code = document.getElementById('courseCodeInput').value.trim().toUpperCase();
  if (!code) return;
  const container = document.getElementById('courseResult');
  container.innerHTML = '<div class="card"><div class="skeleton" style="height:24px;width:35%;margin-bottom:.9rem;"></div><div class="skeleton" style="height:16px;width:60%;"></div><p class="muted small" style="margin-top:.9rem;">Loading graph node...</p></div>';

  try {
    const res = await fetch(`/api/v1/course/${encodeURIComponent(code)}`);
    if (!res.ok) {
      const err = await res.json();
      container.innerHTML = `<div class="alert-error">${esc(typeof err.detail === 'string' ? err.detail : 'Course not found')}</div>`;
      return;
    }
    const d = await res.json();
    const c = d.course || {};
    const chain = d.multi_hop_prerequisite_chain || [];
    const ins = d.instructors || [];
    const unl = d.unlocks_advanced_courses || [];

    container.innerHTML = `
      <div class="card card-elevated rise">
        <div class="course-head">
          <div>
            <span class="badge badge-crimson mono">${esc(c.course_code)}</span>
            <h2>${esc(c.title)}</h2>
            <p class="muted">${esc(c.department)}</p>
          </div>
          <div class="stat-tiles">
            <div class="stat-tile"><span>Semester</span><strong>${esc(c.semester)}</strong></div>
            <div class="stat-tile gold"><span>Credits</span><strong>${esc(c.credits)}</strong></div>
          </div>
        </div>

        <div class="panel-grid">
          <div class="panel">
            <h3>Prerequisite Dependency Chain <span class="badge badge-slate">${chain.length} hop(s)</span></h3>
            ${chain.length ? `<ol class="timeline">${chain.map(p => `
              <li class="tl-item">
                <span class="tl-dot">${esc(p.hop)}</span>
                <div>
                  <span class="badge badge-slate">Hop ${esc(p.hop)}</span>
                  <button class="link-code mono" onclick="quickLookup('${esc(p.prerequisite_code)}')">${esc(p.prerequisite_code)}</button>
                  <div class="muted small">${esc(p.prerequisite_title)}</div>
                </div>
              </li>`).join('')}</ol>`
              : '<p class="muted small">No prior course prerequisites required.</p>'}
          </div>

          <div class="panel">
            <h3>Assigned Faculty</h3>
            ${ins.length ? ins.map(i => `
              <div class="person">
                <span class="avatar">${esc(initials(i.name))}</span>
                <div><strong>${esc(i.name)}</strong><div class="muted small">${esc(i.designation)} • ${esc(i.specialization)}</div></div>
              </div>`).join('')
              : '<p class="muted small">Assigned via semester roster.</p>'}
          </div>

          <div class="panel">
            <h3>Unlocks Advanced Courses</h3>
            ${unl.length ? `<div class="chip-row">${unl.map(u => `<button class="btn-outline mono" onclick="quickLookup('${esc(u)}')">${esc(u)}</button>`).join('')}</div>`
              : '<p class="muted small">No downstream dependent courses.</p>'}
          </div>
        </div>
      </div>
    `;
  } catch (e) {
    container.innerHTML = `<div class="alert-error">Error loading course: ${esc(e.message)}</div>`;
  }
}

document.getElementById('courseCodeInput').addEventListener('keydown', function (e) {
  if (e.key === 'Enter') lookupCourse();
});

window.addEventListener('DOMContentLoaded', function () {
  const code = new URLSearchParams(location.search).get('code');
  if (code) document.getElementById('courseCodeInput').value = code.toUpperCase();
  lookupCourse();
});
</script>
</body>
</html>'''
explorer_html = explorer_html.replace('__HEAD__', HEAD).replace('__NAVBAR__', navbar('explorer')).replace('__FOOTER__', footer).replace('__HELPERS__', HELPERS)

# 4. faculty.html
faculty_html = r'''<!DOCTYPE html>
<html lang="en">
<head>
  __HEAD__
  <title>Faculty Directory | Galgotias University</title>
</head>
<body>
__NAVBAR__
<section class="page-hero" style="--hero-img: url('/static/assets/library-atrium.png'); --hero-pos: center 62%;">
  <div class="page-hero-inner">
    <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Overview</a><span>/</span><span>Faculty Directory</span></nav>
    <h1>University Faculty &amp; Research Directory</h1>
    <p>Search verified faculty profiles by name, research specialization, or academic department.</p>
  </div>
</section>

<main id="main" class="main-wrapper">
  <div class="card card-elevated overlap" style="margin-bottom:1.25rem;">
    <label for="facultySearchInput" class="field-label">Search Faculty</label>
    <div class="search-row" style="max-width:680px;">
      <input id="facultySearchInput" type="text" class="input-field" value="AI" placeholder="Search by name or specialization (e.g. NLP, Machine Learning, Cybersecurity)" autocomplete="off">
      <button onclick="searchFaculty()" class="btn-primary">Search Directory</button>
    </div>
    <div class="sample-chips">
      <button class="chip" onclick="quickFilter('AI')">AI</button>
      <button class="chip" onclick="quickFilter('Machine Learning')">Machine Learning</button>
      <button class="chip" onclick="quickFilter('NLP')">NLP</button>
      <button class="chip" onclick="quickFilter('Cybersecurity')">Cybersecurity</button>
    </div>
  </div>

  <div id="facultyMeta" class="results-meta" aria-live="polite"></div>
  <div id="facultyGrid" class="faculty-grid"></div>
</main>
__FOOTER__
<script>
__HELPERS__

function quickFilter(term) {
  document.getElementById('facultySearchInput').value = term;
  searchFaculty();
}

async function searchFaculty() {
  const q = document.getElementById('facultySearchInput').value.trim() || 'Computer';
  const grid = document.getElementById('facultyGrid');
  const meta = document.getElementById('facultyMeta');
  meta.textContent = '';
  grid.innerHTML = '<div class="card span-all"><div class="skeleton" style="height:20px;width:30%;margin-bottom:.8rem;"></div><p class="muted small">Searching faculty records...</p></div>';

  try {
    const res = await fetch(`/api/v1/faculty?q=${encodeURIComponent(q)}`);
    const data = await res.json();
    if (!data.results || data.results.length === 0) {
      grid.innerHTML = '<div class="card span-all">No faculty members matched your search term.</div>';
      return;
    }
    meta.innerHTML = `Showing <strong>${data.results.length}</strong> profile(s) for <span class="mono">${esc(q)}</span>`;
    grid.innerHTML = data.results.map(f => `
      <article class="faculty-card rise">
        <div>
          <div class="between mb">
            <span class="badge badge-crimson mono">${esc(f.faculty_id)}</span>
            <span class="badge badge-slate">${esc(f.designation)}</span>
          </div>
          <div class="person person-lg">
            <span class="avatar lg">${esc(initials(f.name))}</span>
            <div><h3>${esc(f.name)}</h3><div class="muted small">${esc(f.department)}</div></div>
          </div>
          <p class="spec"><strong>Specialization:</strong> ${esc(f.specialization)}</p>
        </div>
        <div class="faculty-foot">
          <div class="kv-label">Courses</div>
          ${(f.teaches_courses && f.teaches_courses.length)
            ? `<div class="chip-row">${f.teaches_courses.map(codeLink).join('')}</div>`
            : '<span class="mono small">Research Supervision</span>'}
        </div>
      </article>
    `).join('');
  } catch (e) {
    grid.innerHTML = `<div class="alert-error span-all">Error: ${esc(e.message)}</div>`;
  }
}

document.getElementById('facultySearchInput').addEventListener('keydown', function (e) {
  if (e.key === 'Enter') searchFaculty();
});

window.addEventListener('DOMContentLoaded', searchFaculty);
</script>
</body>
</html>'''
faculty_html = faculty_html.replace('__HEAD__', HEAD).replace('__NAVBAR__', navbar('faculty')).replace('__FOOTER__', footer).replace('__HELPERS__', HELPERS)

with open('frontend/templates/index.html', 'w') as f: f.write(index_html)
with open('frontend/templates/assistant.html', 'w') as f: f.write(assistant_html)
with open('frontend/templates/explorer.html', 'w') as f: f.write(explorer_html)
with open('frontend/templates/faculty.html', 'w') as f: f.write(faculty_html)

print('✅ Successfully generated all 4 institutional HTML templates via python script.')

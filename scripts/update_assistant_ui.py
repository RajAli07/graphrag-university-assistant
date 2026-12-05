import os

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Policy Assistant | Galgotias University GraphRAG</title>
  <link rel="stylesheet" href="/static/css/institutional.css">
  <style>
    .workspace-grid { display: grid; grid-template-columns: 1.2fr 1fr; gap: 1.5rem; align-items: start; }
    @media (max-width: 1024px) { .workspace-grid { grid-template-columns: 1fr; } }
    
    .sample-chips { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.75rem; }
    .chip { background: #F1F5F9; border: 1px solid #E2E8F0; border-radius: 6px; padding: 0.35rem 0.75rem; font-size: 0.8rem; color: #334155; cursor: pointer; transition: all 0.15s; }
    .chip:hover { background: var(--brand-soft); border-color: var(--brand-border); color: var(--brand-primary); }

    .override-banner { background: var(--warn-bg); border: 1px solid var(--warn-border); color: var(--warn-text); padding: 0.85rem 1rem; border-radius: 8px; font-size: 0.85rem; margin-bottom: 1.25rem; font-weight: 500; display: flex; align-items: flex-start; gap: 0.6rem; }
    
    .evidence-box { background: #F8FAFC; border: 1px solid var(--border-light); border-radius: 8px; padding: 1.15rem; margin-bottom: 0.85rem; }
    .evidence-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.6rem; padding-bottom: 0.5rem; border-bottom: 1px solid var(--border-light); }
    
    .results-scroll { max-height: 520px; overflow-y: auto; padding-right: 0.35rem; }
    .results-scroll::-webkit-scrollbar { width: 6px; }
    .results-scroll::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 3px; }
  </style>
</head>
<body>
<header class="navbar">
  <div class="nav-container">
    <a href="/" class="brand-group">
      <img src="/static/assets/gu-crest.svg" alt="Galgotias University Crest" class="brand-logo">
      <div>
        <div class="brand-title">Galgotias University</div>
        <div class="brand-subtitle">GraphRAG Academic Intelligence Portal</div>
      </div>
    </a>
    <nav class="nav-links">
      <a href="/" class="nav-link">Overview</a>
      <a href="/assistant" class="nav-link active">Policy Assistant</a>
      <a href="/explorer" class="nav-link">Course Graph</a>
      <a href="/faculty" class="nav-link">Faculty Directory</a>
    </nav>
  </div>
</header>

<main class="main-wrapper">
  <div style="margin-bottom:1.5rem;">
    <h1 style="font-size:1.5rem; font-weight:700; color:var(--text-primary);">Academic Policy &amp; GraphRAG Assistant</h1>
    <p style="color:var(--text-secondary); font-size:0.92rem;">Natural language querying across University Ordinances, Amendment Circulars, and Course Catalogs.</p>
  </div>

  <div class="workspace-grid">
    <div class="card">
      <label style="display:block; font-size:0.85rem; font-weight:600; margin-bottom:0.5rem; color:var(--text-primary);">Natural Language Query</label>
      <div style="display:flex; gap:0.65rem;">
        <input id="queryInput" type="text" class="input-field" placeholder="e.g., What are the prerequisites for CSAI501 and attendance rules?">
        <button id="askBtn" onclick="runQuery()" class="btn-primary">Search</button>
      </div>
      <div class="sample-chips">
        <button class="chip" onclick="setSample('What are the prerequisites for CSAI501 and does a hackathon give attendance relaxation?')">CSAI501 + Hackathon Attendance</button>
        <button class="chip" onclick="setSample('What is the minimum attendance mandate and medical appeal rule?')">Attendance Mandate</button>
        <button class="chip" onclick="setSample('What are the credit requirements and prerequisites for CSAI602?')">CSAI602 Prerequisites</button>
      </div>

      <div id="answerContainer" style="margin-top:1.5rem; display:none;">
        <div id="overrideBox" class="override-banner" style="display:none;"></div>
        
        <div style="margin-bottom:1.25rem;">
          <div style="font-size:0.8rem; font-weight:600; text-transform:uppercase; color:var(--text-muted); margin-bottom:0.4rem;">Verified Document Citations</div>
          <div id="citationsList" style="display:flex; flex-wrap:wrap; gap:0.4rem;"></div>
        </div>

        <div>
          <div style="font-size:0.8rem; font-weight:600; text-transform:uppercase; color:var(--text-muted); margin-bottom:0.6rem;">Retrieved Clauses &amp; Policy Evidence</div>
          <div id="clausesList" class="results-scroll"></div>
        </div>
      </div>
    </div>

    <div class="card">
      <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:1rem; padding-bottom:0.6rem; border-bottom:1px solid var(--border-light);">
        <h2 style="font-size:1.05rem; font-weight:700; color:var(--text-primary);">Knowledge Graph Subgraph Trace</h2>
        <span class="badge badge-crimson mono">NetworkX MultiDiGraph</span>
      </div>
      <div id="graphTraceContainer" style="color:var(--text-secondary); font-size:0.9rem;">
        <p style="color:var(--text-muted);">Submit a query containing a course code (such as <span class="mono" style="color:var(--text-primary);">CSAI501</span>) to inspect live multi-hop prerequisite chains, assigned faculty, and downstream course dependencies.</p>
      </div>
    </div>
  </div>
</main>

<footer class="footer">
  <div class="footer-inner">
    <div>Galgotias University • School of Computing Science &amp; Engineering (AI)</div>
    <div>Engineered by Raj Ali • Hybrid NetworkX + ChromaDB Architecture</div>
  </div>
</footer>

<script>
function setSample(text) {
  document.getElementById('queryInput').value = text;
  runQuery();
}

async function runQuery() {
  const query = document.getElementById('queryInput').value.trim();
  if (!query) return;
  const btn = document.getElementById('askBtn');
  btn.textContent = 'Searching...';
  btn.disabled = true;

  try {
    const res = await fetch('/api/v1/query', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: query, top_k: 5 })
    });
    const data = await res.json();

    document.getElementById('answerContainer').style.display = 'block';
    
    const overrideBox = document.getElementById('overrideBox');
    if (data.policy_conflict_resolution && data.policy_conflict_resolution.length > 0) {
      overrideBox.style.display = 'flex';
      overrideBox.innerHTML = `<span>⚠️</span> <div>${data.policy_conflict_resolution.join(' ')}</div>`;
    } else {
      overrideBox.style.display = 'none';
    }

    const citList = document.getElementById('citationsList');
    citList.innerHTML = (data.verified_citations || []).map(c => `<span class="badge badge-crimson mono">${c}</span>`).join('');

    const clausesList = document.getElementById('clausesList');
    clausesList.innerHTML = (data.semantic_vector_results || []).map(item => {
      let cleanText = item.content
        .replace(/^##\s+/gm, '')
        .replace(/\*\*/g, '')
        .replace(/---/g, '');
      
      return `
        <div class="evidence-box">
          <div class="evidence-header">
            <span class="mono" style="font-weight:600; color:var(--brand-primary); font-size:0.85rem;">${item.metadata.doc_id}</span>
            <span class="badge badge-slate">Relevance: ${(item.similarity_score * 100).toFixed(1)}%</span>
          </div>
          <div style="font-size:0.85rem; color:var(--text-primary); white-space:pre-line; line-height:1.5;">${cleanText.trim()}</div>
        </div>
      `;
    }).join('');

    const graphDiv = document.getElementById('graphTraceContainer');
    if (data.graph_traversal_results && data.graph_traversal_results.length > 0) {
      graphDiv.innerHTML = data.graph_traversal_results.map(g => `
        <div style="background:#F8FAFC; border:1px solid var(--border-light); border-radius:8px; padding:1.15rem; margin-bottom:0.85rem;">
          <div style="font-weight:700; color:var(--text-primary); font-size:1.02rem; margin-bottom:0.2rem;">${g.course.course_code}: ${g.course.title}</div>
          <div style="font-size:0.82rem; color:var(--text-muted); margin-bottom:0.85rem;">${g.course.department} • Semester ${g.course.semester} • ${g.course.credits} Credits</div>
          
          <div style="margin-bottom:0.7rem; font-size:0.85rem;">
            <strong style="color:var(--text-primary);">Prerequisite Chain:</strong>
            <span class="mono" style="color:var(--brand-primary);">${(g.direct_prerequisites && g.direct_prerequisites.length) ? g.direct_prerequisites.join(', ') : 'None'}</span>
          </div>
          
          <div style="margin-bottom:0.7rem; font-size:0.85rem;">
            <strong style="color:var(--text-primary);">Assigned Instructors:</strong>
            <div style="margin-top:0.25rem; display:flex; flex-direction:column; gap:0.2rem;">
              ${(g.instructors || []).map(i => `<div style="color:var(--text-secondary);">${i.name} — <span style="color:var(--text-muted); font-size:0.78rem;">${i.designation} (${i.specialization})</span></div>`).join('') || '<span style="color:var(--text-muted);">Department Faculty Pool</span>'}
            </div>
          </div>

          <div style="font-size:0.85rem;">
            <strong style="color:var(--text-primary);">Unlocks Courses:</strong>
            <span class="mono" style="color:var(--text-secondary);">${(g.unlocks_advanced_courses && g.unlocks_advanced_courses.length) ? g.unlocks_advanced_courses.join(', ') : 'Terminal Elective'}</span>
          </div>
        </div>
      `).join('');
    } else {
      graphDiv.innerHTML = '<p style="color:var(--text-muted);">No explicit course code nodes matched in this query. Semantic policy search was used.</p>';
    }
  } catch (err) {
    alert('Error querying backend: ' + err.message);
  } finally {
    btn.textContent = 'Search';
    btn.disabled = false;
  }
}
</script>
</body>
</html>
'''

os.makedirs('frontend/templates', exist_ok=True)
with open('frontend/templates/assistant.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('✅ Successfully updated assistant.html UI layout without zsh expansion errors.')

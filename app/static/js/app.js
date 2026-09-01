/**
 * TalentAI - Recruiter Dashboard & Live API Explorer Application Logic
 */

const API_BASE = '/api/v1';

// App State
let state = {
  jobs: [],
  candidates: [],
  screenings: [],
  selectedJobId: null,
  activeTab: 'dashboard',
  comparisonCandidateIds: []
};

// DOM Content Loaded
document.addEventListener('DOMContentLoaded', () => {
  initNavigation();
  loadDashboardData();
  initDropzone();
  initModalListeners();
});

// Navigation Controller
function initNavigation() {
  const navItems = document.querySelectorAll('.nav-item');
  navItems.forEach(item => {
    item.addEventListener('click', () => {
      const targetTab = item.getAttribute('data-tab');
      switchTab(targetTab);
    });
  });
}

function switchTab(tabId) {
  state.activeTab = tabId;
  
  document.querySelectorAll('.nav-item').forEach(el => {
    el.classList.toggle('active', el.getAttribute('data-tab') === tabId);
  });
  
  document.querySelectorAll('.tab-section').forEach(el => {
    el.classList.toggle('active', el.id === `tab-${tabId}`);
  });

  // Tab specific refreshes
  if (tabId === 'dashboard') loadDashboardData();
  if (tabId === 'ranker') renderRankerTab();
  if (tabId === 'compare') renderCompareTab();
  if (tabId === 'api-explorer') initApiExplorer();
}

// Data Fetchers
async function loadDashboardData() {
  try {
    const [analyticsRes, jobsRes, candidatesRes] = await Promise.all([
      fetch(`${API_BASE}/analytics/dashboard`),
      fetch(`${API_BASE}/jobs`),
      fetch(`${API_BASE}/candidates`)
    ]);

    const analytics = await analyticsRes.json();
    state.jobs = await jobsRes.json();
    state.candidates = await candidatesRes.json();

    if (!state.selectedJobId && state.jobs.length > 0) {
      state.selectedJobId = state.jobs[0].id;
    }

    renderAnalytics(analytics);
    renderJobsGrid();
    populateJobSelectors();
  } catch (err) {
    console.error('Error loading dashboard data:', err);
  }
}

function renderAnalytics(data) {
  const m = data.metrics || {};
  document.getElementById('stat-active-jobs').innerText = m.active_requisitions || 0;
  document.getElementById('stat-candidates').innerText = m.total_candidates_pool || 0;
  document.getElementById('stat-screenings').innerText = m.total_ai_screenings_run || 0;
  document.getElementById('stat-avg-score').innerText = `${m.average_candidate_match_score || 0}%`;
}

function renderJobsGrid() {
  const container = document.getElementById('jobs-grid');
  if (!container) return;

  container.innerHTML = state.jobs.map(job => `
    <div class="glass-card job-card">
      <div>
        <div class="job-header">
          <div>
            <div class="job-title">${escapeHtml(job.title)}</div>
            <div class="job-client">🏢 ${escapeHtml(job.client_name)}</div>
          </div>
          <span class="pill pill-skill">${escapeHtml(job.employment_type)}</span>
        </div>
        <p style="font-size: 12px; color: var(--text-muted); margin: 8px 0;">📍 ${escapeHtml(job.location)} | 💰 ${escapeHtml(job.salary_range)}</p>
        <p style="font-size: 12px; color: var(--text-muted); line-clamp: 2; display: -webkit-box; -webkit-box-orient: vertical; overflow: hidden;">
          ${escapeHtml(job.description)}
        </p>
        <div class="job-pills">
          ${(job.required_skills || []).map(s => `<span class="pill pill-skill">${escapeHtml(s)}</span>`).join('')}
        </div>
      </div>
      <div style="margin-top: 16px; pt-12; border-top: 1px solid var(--border-color); display: flex; gap: 8px;">
        <button class="btn btn-primary" style="flex: 1; font-size: 12px; padding: 8px;" onclick="triggerBatchScreening('${job.id}')">
          ⚡ Screen Candidates
        </button>
        <button class="btn btn-secondary" style="font-size: 12px; padding: 8px;" onclick="selectJobAndGoToRanker('${job.id}')">
          🏆 Shortlist
        </button>
        <button class="btn btn-secondary" style="font-size: 12px; padding: 8px; color: var(--accent-rose);" onclick="deleteJob('${job.id}')">
          🗑
        </button>
      </div>
    </div>
  `).join('');
}

async function deleteJob(jobId) {
  if (!confirm('Are you sure you want to delete this job requisition?')) return;
  try {
    const res = await fetch(`${API_BASE}/jobs/${jobId}`, { method: 'DELETE' });
    if (res.ok) {
      loadDashboardData();
    } else {
      alert('Failed to delete job.');
    }
  } catch (err) {
    alert('Error deleting job: ' + err.message);
  }
}

function populateJobSelectors() {
  const selectors = ['ranker-job-select', 'upload-job-select', 'compare-job-select'];
  selectors.forEach(id => {
    const el = document.getElementById(id);
    if (el) {
      el.innerHTML = state.jobs.map(j => `<option value="${j.id}" ${j.id === state.selectedJobId ? 'selected' : ''}>${escapeHtml(j.title)} (${escapeHtml(j.client_name)})</option>`).join('');
    }
  });
}

function selectJobAndGoToRanker(jobId) {
  state.selectedJobId = jobId;
  populateJobSelectors();
  switchTab('ranker');
}

// Trigger Batch Screening
async function triggerBatchScreening(jobId) {
  const selectedJob = jobId || state.selectedJobId || (state.jobs[0] ? state.jobs[0].id : null);
  if (!selectedJob) return alert('Please select a valid job requisition first.');

  const overlay = document.getElementById('loading-overlay');
  if (overlay) overlay.classList.add('active');

  try {
    const directive = document.getElementById('agency-directive-input')?.value || '';
    const res = await fetch(`${API_BASE}/screen/batch`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        job_id: selectedJob,
        custom_agency_directive: directive
      })
    });

    const data = await res.json();
    state.screenings = data.rankings || [];
    state.selectedJobId = selectedJob;

    if (overlay) overlay.classList.remove('active');
    switchTab('ranker');
  } catch (err) {
    if (overlay) overlay.classList.remove('active');
    alert('Failed to execute AI screening: ' + err.message);
  }
}

// Render Candidate Ranker
async function renderRankerTab() {
  const jobId = state.selectedJobId || (state.jobs[0] ? state.jobs[0].id : null);
  if (!jobId) return;

  try {
    const res = await fetch(`${API_BASE}/screen/results/${jobId}`);
    state.screenings = await res.json();
    
    if (state.screenings.length === 0) {
      // Auto trigger screening if empty
      await triggerBatchScreening(jobId);
      return;
    }

    const job = state.jobs.find(j => j.id === jobId);
    document.getElementById('ranker-job-title').innerText = job ? job.title : 'Job Requisition';

    const tbody = document.getElementById('candidates-ranker-tbody');
    if (!tbody) return;

    tbody.innerHTML = state.screenings.map((s, idx) => {
      const matchScore = s.overall_match_score;
      let badgeClass = 'match-excellent';
      if (matchScore < 85 && matchScore >= 70) badgeClass = 'match-good';
      if (matchScore < 70 && matchScore >= 50) badgeClass = 'match-fair';
      if (matchScore < 50) badgeClass = 'match-poor';

      const matchedSkills = s.skill_analysis?.matched_required_skills || [];
      const missingSkills = s.skill_analysis?.missing_required_skills || [];

      return `
        <tr>
          <td style="font-weight: 700; color: var(--text-muted);">#${idx + 1}</td>
          <td>
            <div style="font-weight: 700; color: #ffffff; font-size: 14px;">${escapeHtml(s.candidate_name)}</div>
            <div style="font-size: 11px; color: var(--text-dim);">${escapeHtml(s.current_title)}</div>
          </td>
          <td>
            <span class="match-badge ${badgeClass}">${matchScore}% Match</span>
            <div style="font-size: 10px; color: var(--text-dim); margin-top: 2px;">${escapeHtml(s.rating)}</div>
          </td>
          <td>
            <div style="display: flex; gap: 4px; flex-wrap: wrap; max-width: 250px;">
              ${matchedSkills.slice(0, 3).map(sk => `<span class="pill pill-skill">✔ ${escapeHtml(sk)}</span>`).join('')}
              ${missingSkills.slice(0, 2).map(sk => `<span class="pill" style="background: rgba(244,63,94,0.15); color: #f87171;">✖ ${escapeHtml(sk)}</span>`).join('')}
            </div>
          </td>
          <td>
            <div style="font-size: 12px; color: var(--text-muted);">
              ${s.experience_analysis?.candidate_years || 0} yrs exp (Req: ${s.experience_analysis?.required_years || 0} yrs)
            </div>
          </td>
          <td>
            <div style="display: flex; gap: 6px;">
              <button class="btn btn-secondary" style="padding: 6px 12px; font-size: 12px;" onclick="openCandidateModal('${s.candidate_id}')">
                🔍 Scorecard
              </button>
              <button class="btn btn-outline-emerald" style="padding: 6px 12px; font-size: 12px;" onclick="toggleCandidateComparison('${s.candidate_id}')">
                ⚔ Compare
              </button>
            </div>
          </td>
        </tr>
      `;
    }).join('');
  } catch (err) {
    console.error('Error rendering ranker:', err);
  }
}

// Modal Scorecard Drawer
async function openCandidateModal(candId) {
  const screening = state.screenings.find(s => s.candidate_id === candId);
  if (!screening) return;

  const modal = document.getElementById('candidate-modal');
  const body = document.getElementById('candidate-modal-body');

  const synth = screening.qualitative_synthesis || {};
  const scoreB = screening.score_breakdown || {};
  const skillA = screening.skill_analysis || {};

  body.innerHTML = `
    <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 20px; border-bottom: 1px solid var(--border-color); padding-bottom: 16px;">
      <div>
        <h2 style="font-size: 24px; color: #ffffff; margin-bottom: 4px;">${escapeHtml(screening.candidate_name)}</h2>
        <p style="color: var(--accent-cyan); font-size: 14px; font-weight: 600;">${escapeHtml(screening.current_title)}</p>
      </div>
      <div style="text-align: right;">
        <span class="match-badge match-excellent" style="font-size: 18px; padding: 8px 20px;">
          ${screening.overall_match_score}% Match Score
        </span>
        <div style="font-size: 12px; color: var(--text-muted); margin-top: 4px;">${escapeHtml(screening.recommendation)}</div>
      </div>
    </div>

    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 24px;">
      <div class="glass-card" style="padding: 12px; text-align: center;">
        <div style="font-size: 11px; color: var(--text-muted);">Skills Match</div>
        <div style="font-size: 20px; font-weight: 800; color: #60a5fa;">${scoreB.skill_match_score || 0}%</div>
      </div>
      <div class="glass-card" style="padding: 12px; text-align: center;">
        <div style="font-size: 11px; color: var(--text-muted);">Experience Fit</div>
        <div style="font-size: 20px; font-weight: 800; color: #34d399;">${scoreB.experience_score || 0}%</div>
      </div>
      <div class="glass-card" style="padding: 12px; text-align: center;">
        <div style="font-size: 11px; color: var(--text-muted);">Education Score</div>
        <div style="font-size: 20px; font-weight: 800; color: #a78bfa;">${scoreB.education_score || 0}%</div>
      </div>
      <div class="glass-card" style="padding: 12px; text-align: center;">
        <div style="font-size: 11px; color: var(--text-muted);">Semantic Alignment</div>
        <div style="font-size: 20px; font-weight: 800; color: #f472b6;">${scoreB.semantic_score || 0}%</div>
      </div>
    </div>

    <div class="glass-card" style="margin-bottom: 20px; background: rgba(99, 102, 241, 0.08); border-color: rgba(99, 102, 241, 0.2);">
      <h4 style="color: var(--primary); font-size: 14px; margin-bottom: 8px;">📋 Executive Client Summary</h4>
      <p style="font-size: 13px; color: #cbd5e1; font-style: italic;">"${escapeHtml(synth.executive_summary || '')}"</p>
    </div>

    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px;">
      <div class="glass-card">
        <h4 style="color: var(--accent-emerald); font-size: 14px; margin-bottom: 12px;">💪 Verified Key Strengths</h4>
        <ul style="padding-left: 18px; font-size: 13px; color: var(--text-muted);">
          ${(synth.key_strengths || []).map(s => `<li style="margin-bottom: 6px;">${escapeHtml(s)}</li>`).join('')}
        </ul>
      </div>
      <div class="glass-card">
        <h4 style="color: var(--accent-amber); font-size: 14px; margin-bottom: 12px;">⚠ Potential Gaps & Red Flags</h4>
        <ul style="padding-left: 18px; font-size: 13px; color: var(--text-muted);">
          ${(synth.red_flags_and_gaps || []).map(g => `<li style="margin-bottom: 6px;">${escapeHtml(g)}</li>`).join('')}
        </ul>
      </div>
    </div>

    <div class="glass-card" style="margin-bottom: 20px;">
      <h4 style="color: var(--accent-purple); font-size: 14px; margin-bottom: 12px;">🎯 Tailored Recruiter Interview Questions</h4>
      <ul style="padding-left: 18px; font-size: 13px; color: #cbd5e1;">
        ${(synth.suggested_interview_questions || []).map(q => `<li style="margin-bottom: 8px;">${escapeHtml(q)}</li>`).join('')}
      </ul>
    </div>
  `;

  modal.classList.add('active');
}

function initModalListeners() {
  document.getElementById('modal-close-btn')?.addEventListener('click', () => {
    document.getElementById('candidate-modal').classList.remove('active');
  });
}

// Side by Side Comparison
function toggleCandidateComparison(candId) {
  if (!state.comparisonCandidateIds.includes(candId)) {
    if (state.comparisonCandidateIds.length >= 3) {
      return alert('You can compare a maximum of 3 candidates simultaneously.');
    }
    state.comparisonCandidateIds.push(candId);
  }
  switchTab('compare');
}

async function renderCompareTab() {
  const container = document.getElementById('compare-container');
  if (!container) return;

  if (state.comparisonCandidateIds.length === 0) {
    container.innerHTML = `
      <div style="text-align: center; padding: 48px; color: var(--text-muted);">
        <p style="font-size: 18px; margin-bottom: 12px;">⚔ No candidates selected for comparison yet.</p>
        <p style="font-size: 13px;">Go to the Ranked Candidate Shortlist tab and click "Compare" on candidates.</p>
      </div>
    `;
    return;
  }

  const jobId = state.selectedJobId || state.jobs[0]?.id;
  const res = await fetch(`${API_BASE}/candidates/compare`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      job_id: jobId,
      candidate_ids: state.comparisonCandidateIds
    })
  });

  const data = await res.json();
  const comps = data.comparisons || [];

  container.innerHTML = `
    <div style="display: grid; grid-template-columns: repeat(${comps.length}, 1fr); gap: 20px;">
      ${comps.map(c => `
        <div class="glass-card">
          <div style="border-bottom: 1px solid var(--border-color); padding-bottom: 12px; margin-bottom: 16px;">
            <h3 style="color: #ffffff; font-size: 18px;">${escapeHtml(c.candidate_name)}</h3>
            <p style="color: var(--accent-cyan); font-size: 12px;">${escapeHtml(c.current_title)}</p>
            <div style="margin-top: 8px;">
              <span class="match-badge match-excellent">${c.overall_match_score}% Match</span>
            </div>
          </div>

          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Skills Score</div>
            <div class="progress-bar" style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px; overflow: hidden;">
              <div style="width: ${c.score_breakdown?.skill_match_score || 0}%; background: var(--primary); height: 100%;"></div>
            </div>
          </div>

          <div style="margin-bottom: 16px;">
            <div style="font-size: 12px; color: var(--text-muted); margin-bottom: 4px;">Experience Score</div>
            <div class="progress-bar" style="background: rgba(255,255,255,0.1); height: 8px; border-radius: 4px; overflow: hidden;">
              <div style="width: ${c.score_breakdown?.experience_score || 0}%; background: var(--accent-emerald); height: 100%;"></div>
            </div>
          </div>

          <div style="margin-bottom: 16px;">
            <h4 style="font-size: 12px; color: var(--accent-emerald); margin-bottom: 6px;">Top Strengths</h4>
            <ul style="padding-left: 16px; font-size: 11px; color: var(--text-muted);">
              ${(c.qualitative_synthesis?.key_strengths || []).slice(0, 2).map(s => `<li>${escapeHtml(s)}</li>`).join('')}
            </ul>
          </div>
        </div>
      `).join('')}
    </div>
  `;
}

// Dropzone File Upload
function initDropzone() {
  const dropzone = document.getElementById('resume-dropzone');
  const fileInput = document.getElementById('resume-file-input');
  if (!dropzone || !fileInput) return;

  dropzone.addEventListener('click', () => fileInput.click());

  dropzone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropzone.classList.add('dragover');
  });

  dropzone.addEventListener('dragleave', () => dropzone.classList.remove('dragover'));

  dropzone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropzone.classList.remove('dragover');
    if (e.dataTransfer.files.length) handleFileUpload(e.dataTransfer.files[0]);
  });

  fileInput.addEventListener('change', (e) => {
    if (e.target.files.length) handleFileUpload(e.target.files[0]);
  });
}

async function handleFileUpload(file) {
  const formData = new FormData();
  formData.append('file', file);

  const statusEl = document.getElementById('upload-status');
  if (statusEl) statusEl.innerText = `Uploading and parsing ${file.name}...`;

  try {
    const res = await fetch(`${API_BASE}/resumes/upload`, {
      method: 'POST',
      body: formData
    });
    const data = await res.json();
    if (statusEl) statusEl.innerText = `✔ ${file.name} parsed successfully as candidate '${data.candidate?.name}'! Triggering match...`;
    
    // Automatically trigger batch screen for current job
    const jobId = document.getElementById('upload-job-select')?.value || state.selectedJobId;
    if (jobId) await triggerBatchScreening(jobId);
  } catch (err) {
    if (statusEl) statusEl.innerText = `✖ Upload failed: ${err.message}`;
  }
}

// Exporters
function exportShortlist(format) {
  const jobId = state.selectedJobId || (state.jobs[0] ? state.jobs[0].id : '');
  if (!jobId) return alert('No job selected');
  window.open(`${API_BASE}/screen/export/${jobId}?format=${format}`, '_blank');
}

// Live API Explorer
function initApiExplorer() {
  const endpointSel = document.getElementById('api-endpoint-select');
  if (!endpointSel) return;

  endpointSel.addEventListener('change', updateApiExplorerCode);
  updateApiExplorerCode();
}

function updateApiExplorerCode() {
  const ep = document.getElementById('api-endpoint-select').value;
  const curlBox = document.getElementById('curl-code-box');
  const pyBox = document.getElementById('python-code-box');

  if (ep === 'screen-single') {
    curlBox.innerText = `curl -X POST "http://localhost:8000/api/v1/screen/single" \\\n  -H "Content-Type: application/json" \\\n  -d '{\n    "job_id": "job-101",\n    "candidate_id": "cand-001"\n  }'`;
    pyBox.innerText = `import requests\n\nurl = "http://localhost:8000/api/v1/screen/single"\npayload = {\n    "job_id": "job-101",\n    "candidate_id": "cand-001"\n}\nresponse = requests.post(url, json=payload)\nprint(response.json())`;
  } else if (ep === 'list-jobs') {
    curlBox.innerText = `curl -X GET "http://localhost:8000/api/v1/jobs"`;
    pyBox.innerText = `import requests\n\nresponse = requests.get("http://localhost:8000/api/v1/jobs")\nprint(response.json())`;
  } else {
    curlBox.innerText = `curl -X GET "http://localhost:8000/api/v1/candidates"`;
    pyBox.innerText = `import requests\n\nresponse = requests.get("http://localhost:8000/api/v1/candidates")\nprint(response.json())`;
  }
}

async function executeApiCall() {
  const ep = document.getElementById('api-endpoint-select').value;
  const resultBox = document.getElementById('api-result-box');
  resultBox.innerText = 'Sending request to API...';

  try {
    let res;
    if (ep === 'screen-single') {
      res = await fetch(`${API_BASE}/screen/single`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ job_id: 'job-101', candidate_id: 'cand-001' })
      });
    } else if (ep === 'list-jobs') {
      res = await fetch(`${API_BASE}/jobs`);
    } else {
      res = await fetch(`${API_BASE}/candidates`);
    }
    const data = await res.json();
    resultBox.innerText = JSON.stringify(data, null, 2);
  } catch (err) {
    resultBox.innerText = 'API Error: ' + err.message;
  }
}

// Helper Utilities
function escapeHtml(str) {
  if (!str) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

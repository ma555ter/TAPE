"""
Glyph Tape: Interactive 3D/2D Mobius Strip & Transition Graph Generator
Generates a self-contained interactive HTML visualization (zero external dependencies)
displaying the 21-level Mobius strip, 180° twist at L_0 = 24, antipodal sections,
and live Gardiner hieroglyphic cascade inspection.
"""
import json
import os
from typing import Dict, Any, List

from src.core.tape import MobiusGlyphTape
from src.core.cycles import CycleSynchronizer
from src.core.gardiner import LEVEL_SIGN_REGISTRY


def build_visualization_payload(tape: MobiusGlyphTape = None) -> Dict[str, Any]:
    tape = tape or MobiusGlyphTape()
    sync = CycleSynchronizer(tape)

    levels_data: List[Dict[str, Any]] = []
    for lvl in tape.levels:
        signs = LEVEL_SIGN_REGISTRY.get(lvl.index, [])
        sample_glyphs = [
            f"{s.glyph} {s.gardiner_code} ({s.transliteration})" for s in signs[:8]
        ]
        levels_data.append({
            "index": lvl.index,
            "label": lvl.label,
            "formula": lvl.formula,
            "nodes": lvl.nodes,
            "range": f"{lvl.node_range[0]}–{lvl.node_range[1]}" if lvl.node_range else "—",
            "cumulative": lvl.cumulative,
            "domain": sync.GARDINER_MAP.get(lvl.index, "Замыкающий предел каскада"),
            "sample_glyphs": sample_glyphs,
        })

    sections_data = []
    for k in range(0, 11):
        sec = tape.antipodal_section(k)
        sections_data.append({
            "section": k,
            "front_label": sec["front_plus"].label,
            "front_nodes": sec["front_plus"].nodes,
            "back_label": sec["back_minus"].label,
            "back_nodes": sec["back_minus"].nodes,
            "density": sec["density"],
        })

    return {
        "meta": {
            "total_nodes": tape.total_active_nodes,
            "mobius_states": sync.MOBIUS_STATES,
            "half_cycle": sync.HALF_TICK_CYCLE,
            "full_cycle": sync.FULL_TICK_CYCLE,
            "absolute_period": sync.ABSOLUTE_PERIOD,
        },
        "levels": levels_data,
        "sections": sections_data,
    }


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mobius Glyph Tape — Interactive 3D/2D Topology</title>
<style>
  :root {
    --bg: #0b0f19;
    --panel: #131a2a;
    --border: #243049;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --gold: #fbbf24;
    --emerald: #34d399;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    display: grid;
    grid-template-columns: 1fr 390px;
    height: 100vh;
    overflow: hidden;
  }
  #canvas-wrap {
    position: relative;
    width: 100%;
    height: 100%;
    background: radial-gradient(circle at center, #162038 0%, #0b0f19 75%);
  }
  canvas { display: block; width: 100%; height: 100%; cursor: grab; }
  canvas:active { cursor: grabbing; }
  .hud-top {
    position: absolute;
    top: 16px;
    left: 20px;
    pointer-events: none;
  }
  .hud-top h1 { font-size: 18px; font-weight: 700; letter-spacing: 0.4px; }
  .hud-top p { font-size: 12px; color: var(--muted); margin-top: 4px; }
  .controls {
    position: absolute;
    bottom: 18px;
    left: 20px;
    display: flex;
    gap: 10px;
    align-items: center;
    background: rgba(19, 26, 42, 0.88);
    border: 1px solid var(--border);
    padding: 8px 14px;
    border-radius: 10px;
    backdrop-filter: blur(6px);
  }
  button {
    background: #1e293b;
    color: var(--text);
    border: 1px solid var(--border);
    padding: 6px 12px;
    border-radius: 6px;
    cursor: pointer;
    font-size: 12px;
  }
  button:hover { border-color: var(--accent); color: var(--accent); }
  aside {
    background: var(--panel);
    border-left: 1px solid var(--border);
    padding: 18px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .card {
    background: #0f1523;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px;
  }
  .card h2 { font-size: 13px; color: var(--accent); text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 8px; }
  .metric-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; font-size: 12px; }
  .metric span { display: block; color: var(--muted); font-size: 11px; }
  .metric strong { font-size: 14px; color: var(--gold); }
  .level-list { max-height: 250px; overflow-y: auto; display: flex; flex-direction: column; gap: 4px; }
  .lvl-item {
    display: flex;
    justify-content: space-between;
    padding: 6px 8px;
    border-radius: 6px;
    font-size: 12px;
    cursor: pointer;
    border: 1px solid transparent;
  }
  .lvl-item:hover { background: #182236; }
  .lvl-item.active { background: #1a2842; border-color: var(--accent); }
  .lvl-item.pivot { border-left: 3px solid var(--gold); }
  .glyph-box {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 8px;
  }
  .glyph-chip {
    background: #182236;
    border: 1px solid var(--border);
    padding: 4px 8px;
    border-radius: 6px;
    font-size: 13px;
  }
</style>
</head>
<body>
<div id="canvas-wrap">
  <div class="hud-top">
    <h1>MOBIUS GLYPH TAPE (L₋₁₀ … L₁₀)</h1>
    <p>3972 активных узла · Двойной период 7944 · Абсолютный резонанс 333 648 тактов</p>
  </div>
  <canvas id="scene"></canvas>
  <div class="controls">
    <button id="btn-toggle">Пауза</button>
    <button id="btn-step">Шаг +1</button>
    <span style="font-size:12px;color:var(--muted);">Такт цикла (0..39): <strong id="step-label" style="color:var(--emerald)">0</strong></span>
  </div>
</div>

<aside>
  <div class="card">
    <h2>Инварианты системы</h2>
    <div class="metric-grid">
      <div class="metric"><span>Активных узлов (V)</span><strong>3 972</strong></div>
      <div class="metric"><span>Состояний Мёбиуса (2V)</span><strong>7 944</strong></div>
      <div class="metric"><span>Мёбиус-цикл тактов</span><strong>1 008 (2×504)</strong></div>
      <div class="metric"><span>Абсолютный резонанс</span><strong>333 648</strong></div>
    </div>
  </div>

  <div class="card" id="inspector">
    <h2>Инспектор уровня</h2>
    <div id="inspector-body" style="font-size:12px;line-height:1.5;"></div>
  </div>

  <div class="card">
    <h2>21 структурный уровень (клик для выбора)</h2>
    <div class="level-list" id="level-list"></div>
  </div>
</aside>

<script>
const DATA = __PAYLOAD_JSON__;
const canvas = document.getElementById('scene');
const ctx = canvas.getContext('2d');

let width = canvas.width = canvas.parentElement.clientWidth;
let height = canvas.height = canvas.parentElement.clientHeight;
window.addEventListener('resize', () => {
  width = canvas.width = canvas.parentElement.clientWidth;
  height = canvas.height = canvas.parentElement.clientHeight;
});

let rotX = 0.52, rotY = -0.35;
let dragging = false, lastX = 0, lastY = 0;
let playing = true;
let animStep = 0; // 0..39 (40-step double Mobius traversal)
let selectedIdx = 10; // Default L_0 (index 10 in array)

canvas.addEventListener('mousedown', e => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
window.addEventListener('mouseup', () => dragging = false);
window.addEventListener('mousemove', e => {
  if (!dragging) return;
  rotY += (e.clientX - lastX) * 0.007;
  rotX += (e.clientY - lastY) * 0.007;
  lastX = e.clientX; lastY = e.clientY;
});

document.getElementById('btn-toggle').onclick = (e) => {
  playing = !playing;
  e.target.textContent = playing ? 'Пауза' : 'Пуск';
};
document.getElementById('btn-step').onclick = () => {
  playing = false;
  document.getElementById('btn-toggle').textContent = 'Пуск';
  animStep = (animStep + 1) % 40;
  selectedIdx = animStep % 20;
  renderSidebarSelection();
};

function project3D(x, y, z) {
  // Rotate X
  let y1 = y * Math.cos(rotX) - z * Math.sin(rotX);
  let z1 = y * Math.sin(rotX) + z * Math.cos(rotX);
  // Rotate Y
  let x2 = x * Math.cos(rotY) + z1 * Math.sin(rotY);
  let z2 = -x * Math.sin(rotY) + z1 * Math.cos(rotY);
  const scale = 520 / (520 + z2);
  return { x: width / 2 + x2 * scale, y: height / 2 + y1 * scale, z: z2, scale };
}

function mobiusPoint(u, v, R = 185, halfWidth = 58) {
  const x = (R + v * halfWidth * Math.cos(u / 2)) * Math.cos(u);
  const y = (R + v * halfWidth * Math.cos(u / 2)) * Math.sin(u);
  const z = v * halfWidth * Math.sin(u / 2);
  return project3D(x, y, z);
}

function renderSidebarSelection() {
  const lvl = DATA.levels[selectedIdx];
  document.querySelectorAll('.lvl-item').forEach((el, i) => {
    el.classList.toggle('active', i === selectedIdx);
  });
  const glyphsHtml = lvl.sample_glyphs.length
    ? `<div class="glyph-box">${lvl.sample_glyphs.map(g => `<span class="glyph-chip">${g}</span>`).join('')}</div>`
    : '';
  document.getElementById('inspector-body').innerHTML = `
    <div><strong>Уровень:</strong> <span style="color:var(--gold)">${lvl.label}</span> (${lvl.formula})</div>
    <div><strong>Активных узлов:</strong> ${lvl.nodes} (диапазон: ${lvl.range})</div>
    <div><strong>Накопительный итог:</strong> ${lvl.cumulative} / 3972</div>
    <div><strong>Проекция Гардинера:</strong> ${lvl.domain}</div>
    ${glyphsHtml}
  `;
}

const listEl = document.getElementById('level-list');
DATA.levels.forEach((lvl, idx) => {
  const div = document.createElement('div');
  div.className = 'lvl-item' + (lvl.index === 0 ? ' pivot' : '');
  div.innerHTML = `<span><strong>${lvl.label}</strong> · ${lvl.formula}</span><span>${lvl.nodes}</span>`;
  div.onclick = () => { selectedIdx = idx; renderSidebarSelection(); };
  listEl.appendChild(div);
});
renderSidebarSelection();

let frame = 0;
function draw() {
  ctx.clearRect(0, 0, width, height);

  if (playing) {
    frame++;
if (frame % 28 === 0) {
animStep = (animStep + 1) % 40;
selectedIdx = animStep % 20;
renderSidebarSelection();
}
rotY += 0.0025;
}
const phaseSign = animStep < 20 ? '+' : '-';
document.getElementById('step-label').textContent = ${animStep} (сторона ${phaseSign});
// Draw Mobius mesh grid
const uSteps = 84;
const vSteps = 8;
for (let i = 0; i < uSteps; i++) {
const u0 = (i / uSteps) * Math.PI * 2;
const u1 = ((i + 1) / uSteps) * Math.PI * 2;
for (let j = 0; j < vSteps; j++) {
const v0 = -1 + (2 * j) / vSteps;
const v1 = -1 + (2 * (j + 1)) / vSteps;
const p00 = mobiusPoint(u0, v0);
const p10 = mobiusPoint(u1, v0);
const p11 = mobiusPoint(u1, v1);
const p01 = mobiusPoint(u0, v1);
ctx.beginPath();
ctx.moveTo(p00.x, p00.y);
ctx.lineTo(p10.x, p10.y);
ctx.lineTo(p11.x, p11.y);
ctx.lineTo(p01.x, p01.y);
ctx.closePath();
ctx.strokeStyle = 'rgba(56, 189, 248, 0.16)';
ctx.fillStyle = 'rgba(30, 41, 59, 0.22)';
ctx.fill();
ctx.stroke();
}
}
// Plot 21 levels along the 40-step double loop (u from 0 to 4*PI)
DATA.levels.forEach((lvl, idx) => {
const u = (idx / 20) * Math.PI * 2;
const v = 0.72;
const pt = mobiusPoint(u, v);
const isPivot = lvl.index === 0;
const isSelected = idx === selectedIdx;
ctx.beginPath();
ctx.arc(pt.x, pt.y, isSelected ? 7.5 : (isPivot ? 6 : 4), 0, Math.PI * 2);
ctx.fillStyle = isSelected ? '#34d399' : (isPivot ? '#fbbf24' : '#38bdf8');
ctx.fill();
if (isPivot || isSelected || lvl.index === -10 || lvl.index === 10) {
ctx.fillStyle = '#f8fafc';
ctx.font = 'bold 11px sans-serif';
ctx.fillText(${lvl.label} (${lvl.nodes}), pt.x + 9, pt.y + 4);
}
});
// Animated traversal cursor across the full 4*PI Mobius double turn
const cursorU = (animStep / 40) * Math.PI * 4;
const cursorPt = mobiusPoint(cursorU, 0.72);
ctx.beginPath();
ctx.arc(cursorPt.x, cursorPt.y, 10, 0, Math.PI * 2);
ctx.strokeStyle = '#fbbf24';
ctx.lineWidth = 2;
ctx.stroke();
requestAnimationFrame(draw);
}
draw();



"""
def export_mobius_html(output_path: str = "exports/mobius_tape.html", tape: MobiusGlyphTape = None) -> str:
    """Generates a standalone interactive 3D/2D HTML visualization of the Mobius Glyph Tape."""
parent = os.path.dirname(output_path)
if parent:
    os.makedirs(parent, exist_ok=True)
payload = build_visualization_payload(tape)
html_content = HTML_TEMPLATE.replace("PAYLOAD_JSON", json.dumps(payload, ensure_ascii=False))
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)
return output_path

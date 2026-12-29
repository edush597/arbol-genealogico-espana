(() => {
'use strict';
const D = window.D, NS = 'http://www.w3.org/2000/svg';
const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const pon = (e, a, k) => {
  for (const [x, v] of Object.entries(a || {})) {
    if (x.startsWith('aria-') && typeof v === 'boolean') { e.setAttribute(x, String(v)); continue; }
    if (v == null || v === false) continue;
    if (x === 'class') e.setAttribute('class', v); else if (x === 'html') e.innerHTML = v;
    else if (x.startsWith('on')) e.addEventListener(x.slice(2), v); else e.setAttribute(x, v === true ? '' : v);
  }
  for (const c of k.flat(3)) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(c));
  return e;
};
const el = (t, a, ...k) => pon(document.createElement(t), a, k);
const sv = (t, a, ...k) => pon(document.createElementNS(NS, t), a, k);
const ic = n => { const s = sv('svg', { class: 'i' }); s.append(sv('use', { href: '#i-' + n })); return s; };
const norm = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const sinHtml = s => s.replace(/<[^>]+>/g, '');
const llena = (n, ...k) => n.replaceChildren(...k.flat(4).filter(x => x != null && x !== false && x !== 0 && x !== ''));

// ---------- Datos derivados ----------
const P = Object.fromEntries(D.personas.map(p => [p.id, p]));
const HI = Object.fromEntries(D.historias.map(h => [h.id, h]));
const DOC = Object.fromEntries(D.docs.map(d => [d.id, d]));
const LU = Object.fromEntries(D.lugares.map(l => [l.id, l]));
const CAP = Object.fromEntries(D.capitulos.map(c => [c.n, c]));
const RAIZ = D.raiz || '1';
const NRAIZ = (P[RAIZ].c || P[RAIZ].n).split(/[|,]/)[0].trim();
const hijos = {}, prof = { [RAIZ]: 0 };
for (const p of D.personas) for (const q of [p.padre, p.madre]) if (q) (hijos[q] ||= []).push(p.id);
(function baja(id) { const p = P[id]; for (const q of [p.padre, p.madre]) if (q && P[q] && prof[q] == null) { prof[q] = prof[id] + 1; baja(q); } })(RAIZ);
const esMujer = id => /^\d+$/.test(id) ? +id % 2 === 1 : false;
function parentesco(id) {
  const d = prof[id]; if (!d) return '';
  const f = esMujer(id);
  const b = d === 1 ? (f ? 'Madre' : 'Padre') : d === 2 ? (f ? 'Abuela' : 'Abuelo') : d === 3 ? (f ? 'Bisabuela' : 'Bisabuelo')
    : d === 4 ? (f ? 'Tatarabuela' : 'Tatarabuelo') : `${d - 1}.${f ? 'ª abuela' : 'º abuelo'}`;
  return b + ' de ' + NRAIZ;
}
const nombreCorto = p => p.id === RAIZ ? NRAIZ : p.c ? p.c.replace('|', ' ') : p.n.split(',')[0];
const iniciales = p => p.id === RAIZ ? NRAIZ[0] : nombreCorto(p).replace(/[«»¿?]/g, '').split(/\s+/).filter(w => /^[A-ZÁÉÍÓÚÑ]/.test(w)).slice(0, 2).map(w => w[0]).join('') || '?';
const inic = (p, g) => el('span', { class: `inic r-${p.rama || ''}${g ? ' g' : ''}` }, iniciales(p));
const SEG = { s: 'Con papel', p: 'Probable', h: 'Pista, sin comprobar' };
const evDe = id => D.eventos.filter(e => e.p.includes(id));
const docDe = id => D.docs.filter(d => d.personas.includes(id));
const AÑOS = D.eventos.filter(e => e.y).map(e => e.y), AMIN = AÑOS.length ? Math.min(...AÑOS) : 1800, AMAX = AÑOS.length ? Math.max(...AÑOS) : new Date().getFullYear();

// ---------- Lienzo con zoom y arrastre (abanico y mapa) ----------
function lienzo(svg, g, alCambiar) {
  const st = { k: 1, x: 0, y: 0, min: .05, max: 12, movido: false };
  const aplica = () => { g.setAttribute('transform', `translate(${st.x},${st.y}) scale(${st.k})`); alCambiar && alCambiar(st); };
  const pos = e => { const r = svg.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const zoomEn = (px, py, f) => { const k = Math.min(st.max, Math.max(st.min, st.k * f)); f = k / st.k; st.x = px - (px - st.x) * f; st.y = py - (py - st.y) * f; st.k = k; aplica(); };
  svg.addEventListener('wheel', e => { e.preventDefault(); const [x, y] = pos(e); zoomEn(x, y, Math.exp(-e.deltaY * (e.ctrlKey ? .01 : .0016))); }, { passive: false });
  const dedos = new Map(); let ini = null;
  svg.addEventListener('pointerdown', e => { dedos.set(e.pointerId, pos(e)); st.movido = false; ini = pos(e); });
  svg.addEventListener('pointermove', e => {
    if (!dedos.has(e.pointerId)) return;
    const antes = dedos.get(e.pointerId), ahora = pos(e);
    if (dedos.size === 1) {
      if (!st.movido && Math.hypot(ahora[0] - ini[0], ahora[1] - ini[1]) < 5) return;
      if (!st.movido) { st.movido = true; try { svg.setPointerCapture(e.pointerId); } catch (_) {} }
      st.x += ahora[0] - antes[0]; st.y += ahora[1] - antes[1]; aplica();
    } else if (dedos.size === 2) {
      const otro = [...dedos.entries()].find(([i]) => i !== e.pointerId)[1];
      const d0 = Math.hypot(antes[0] - otro[0], antes[1] - otro[1]), d1 = Math.hypot(ahora[0] - otro[0], ahora[1] - otro[1]);
      st.movido = true; if (d0 > 0) zoomEn((ahora[0] + otro[0]) / 2, (ahora[1] + otro[1]) / 2, d1 / d0);
    }
    dedos.set(e.pointerId, ahora);
  });
  const suelta = e => { dedos.delete(e.pointerId); };
  svg.addEventListener('pointerup', suelta); svg.addEventListener('pointercancel', suelta);
  svg.addEventListener('click', e => { if (st.movido) { e.stopPropagation(); e.preventDefault(); st.movido = false; } }, true);
  return {
    st, aplica, zoomEn,
    boton: f => { const r = svg.getBoundingClientRect(); zoomEn(r.width / 2, r.height / 2, f); },
    encaja(x0, y0, x1, y1, m = [90, 60, 110, 60]) {
      const r = svg.getBoundingClientRect(), w = r.width - m[1] - m[3], h = r.height - m[0] - m[2];
      st.k = Math.min(w / (x1 - x0), h / (y1 - y0)); st.x = m[3] + (w - (x1 - x0) * st.k) / 2 - x0 * st.k; st.y = m[0] + (h - (y1 - y0) * st.k) / 2 - y0 * st.k; aplica();
    },
    centra(x, y, k) { const r = svg.getBoundingClientRect(); st.k = k; st.x = r.width / 2 - x * k; st.y = r.height / 2 - y * k; aplica(); }
  };
}
const pildoraZoom = (lz, id) => el('div', { class: 'pildora zoom' },
  el('button', { 'aria-label': 'Alejar', onclick: () => lz().boton(1 / 1.35) }, ic('menos')),
  el('output', { id }, '100%'),
  el('button', { 'aria-label': 'Acercar', onclick: () => lz().boton(1.35) }, ic('mas')));
const botonPantalla = () => el('button', { class: 'pildora redonda pantalla', 'aria-label': 'Pantalla completa', onclick: () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().catch(() => {}) }, ic('pantalla'));

// ---------- Árbol en abanico ----------
const AB = { gens: innerWidth < 760 ? 5 : 9, pistas: true, herm: true, sel: null, lz: null, celdas: {} };
let A0 = 191, A1 = -11; const R0 = 50, T = 106, FH = 15, LW = [0, 10, 5, 3, 2.2, 1.6, 1.3, 1.1, 1, 1, 1];
const DUDOSO = /probable|sin confirmar|sin demostrar|solo árbol/i;
function arma(id, d) {
  const p = P[id], n = { p, d, k: [] };
  if (d < AB.gens) n.k = [p.padre, p.madre].map((x, i) => x && P[x] && (AB.pistas || P[x].seg !== 'h') ? arma(x, d + 1) : { vacio: true, hijo: x ? null : id, es: i, d: d + 1, k: [], w: (LW[d] || 1) / 2 });
  n.w = Math.max(n.k.reduce((a, b) => a + b.w, 0), LW[d] || 1);
  return n;
}
function reparte(n, t0, t1) { n.t0 = t0; n.t1 = t1; const s = n.k.reduce((a, b) => a + b.w, 0); let t = t0; for (const k of n.k) { const dt = (t1 - t0) * k.w / s; reparte(k, t, t + dt); t += dt; } }
const ang = t => (A0 + (A1 - A0) * t) * Math.PI / 180;
const pt = (r, a) => [r * Math.cos(a), -r * Math.sin(a)];
function cuña(r0, r1, t0, t1) {
  const a0 = ang(t0), a1 = ang(t1), g = (a0 - a1) > Math.PI ? 1 : 0;
  const [x0, y0] = pt(r1, a0), [x1, y1] = pt(r1, a1), [x2, y2] = pt(r0, a1), [x3, y3] = pt(r0, a0);
  return `M${x0} ${y0}A${r1} ${r1} 0 ${g} 1 ${x1} ${y1}L${x2} ${y2}A${r0} ${r0} 0 ${g} 0 ${x3} ${y3}Z`;
}
function pintaAbanico(encajar) {
  const g = $('#gAbanico'); g.replaceChildren(); AB.celdas = {};
  AB.vert = innerWidth < 760; A0 = AB.vert ? 101 : 191; A1 = AB.vert ? -101 : -11;
  const raiz = arma(RAIZ, 0); reparte(raiz, 0, 1);
  let maxd = 0;
  (function pinta(n) {
    if (n.d > 0) {
      maxd = Math.max(maxd, n.d);
      const r0 = R0 + (n.d - 1) * T, r1 = r0 + T, d = cuña(r0, r1, n.t0, n.t1);
      if (n.vacio) {
        const h = sv('g', { class: 'hueco' }, sv('path', { d }));
        if (n.hijo && n.hijo !== RAIZ) {
          const quien = `${n.es ? 'Madre' : 'Padre'} de ${P[n.hijo].n.split(',')[0].replace(/^La /, 'la ')}`;
          pon(h, { class: 'hueco q', 'data-hijo': n.hijo, 'data-es': n.es, 'data-t': quien + ': aún no se sabe', tabindex: 0, role: 'button', 'aria-label': quien + ': aún no se sabe' }, []);
          const rq = (r0 + r1) / 2, [qx, qy] = pt(rq, ang((n.t0 + n.t1) / 2));
          if ((n.t1 - n.t0) * Math.abs(A0 - A1) * Math.PI / 180 * rq >= 15) h.append(sv('text', { x: qx, y: qy + 6, 'font-size': 17 }, '?'));
        }
        g.append(h);
      } else {
        const p = n.p, c = sv('g', { class: `celda${p.seg === 'h' ? ' pista' : ''}`, 'data-p': p.id, tabindex: 0, role: 'button', 'aria-label': p.n });
        c.append(sv('path', { d, class: 'r-' + p.rama }));
        if (p.seg === 'p') c.append(sv('path', { d, fill: 'url(#raya)', 'pointer-events': 'none' }));
        const hs = AB.herm && (p.herm || []).length ? p.herm : null, rt = hs ? r1 - FH : r1;
        const tm = (n.t0 + n.t1) / 2, a = ang(tm), rm = (r0 + rt) / 2, [x, y] = pt(rm, a), gr = a * 180 / Math.PI;
        const ancho = (n.t1 - n.t0) * Math.abs(A0 - A1) * Math.PI / 180 * rm; let rot = -gr; if (rot > 90) rot -= 180; if (rot < -90) rot += 180;
        const nom = nombreCorto(p), cabe = rt - r0 - 18;
        const fsT = n.d <= 2 ? 21 : 17.5;
        if (!AB.vert && ancho >= Math.max(150, nom.length * fsT * .5 + 30)) {
          const idp = 'arco' + (AB.n = (AB.n || 0) + 1), ra = rm - 5, [ax, ay] = pt(ra, ang(n.t0)), [bx, by] = pt(ra, ang(n.t1));
          c.append(sv('path', { id: idp, d: `M${ax} ${ay}A${ra} ${ra} 0 0 1 ${bx} ${by}`, class: 'guia' }));
          const tx = sv('text', { 'text-anchor': 'middle', 'font-size': fsT });
          tx.append(sv('textPath', { href: '#' + idp, startOffset: '50%' }, nom));
          c.append(tx);
          if (p.dato) {
            const id2 = idp + 'b', rb = rm - 24, [cx, cy] = pt(rb, ang(n.t0)), [dx, dy] = pt(rb, ang(n.t1));
            c.append(sv('path', { id: id2, d: `M${cx} ${cy}A${rb} ${rb} 0 0 1 ${dx} ${dy}`, class: 'guia' }));
            const t2 = sv('text', { 'text-anchor': 'middle', 'font-size': 11, class: 'dato' }); t2.append(sv('textPath', { href: '#' + id2, startOffset: '50%' }, p.dato)); c.append(t2);
          }
        } else if (ancho >= 13) {
          const base = n.d <= 2 ? 17 : 14.5, fs = Math.max(8.5, Math.min(base, base * cabe / (nom.length * base * .47)));
          const dos = ancho >= 34 && p.dato;
          const tx = sv('text', { transform: `translate(${x} ${y}) rotate(${rot})`, 'text-anchor': 'middle', 'font-size': fs });
          tx.append(sv('tspan', { x: 0, dy: dos ? -2 : fs * .32 }, nom));
          if (dos) tx.append(sv('tspan', { x: 0, dy: 13, class: 'dato', 'font-size': 9.5 }, p.dato));
          c.append(tx);
        }
        (AB.celdas[p.id] ||= []).push({ c, x, y });
        g.append(c);
        if (hs) {
          // Los hermanos: una franja de teselas en el borde de fuera, junto a sus padres
          const esc = Math.abs(A0 - A1) * Math.PI / 180 * (r1 - FH / 2), tw = Math.min((n.t1 - n.t0) / hs.length, 24 / esc), ta = tm - tw * hs.length / 2, de = nombreCorto(p);
          if (tw * esc < 2.6) g.append(sv('g', { class: 'herm', 'data-p': p.id, 'data-t': `${hs.length} hermanos de ${de}` }, sv('path', { d: cuña(r1 - FH + 1.5, r1 - 1.5, n.t0, n.t1) })));
          else hs.forEach((h, i) => {
            const q = P[h], nh = q ? q.n.split(',')[0] : h, dud = DUDOSO.test(q ? (q.bio || '').split('.')[0] : h);
            g.append(sv('g', { class: 'herm' + (dud ? ' dud' : ''), 'data-p': p.id, 'data-h': q ? h : '', 'data-t': `${nh} · de los hermanos de ${de}` }, sv('path', { d: cuña(r1 - FH + 1.5, r1 - 1.5, ta + tw * i, ta + tw * (i + 1)) })));
          });
        }
      }
    }
    n.k.forEach(pinta);
  })(raiz);
  const r = sv('g', { class: 'celda raiz', 'data-p': RAIZ, tabindex: 0, role: 'button', 'aria-label': NRAIZ });
  r.append(sv('circle', { r: R0 - 7 }), sv('text', { y: 9, 'font-size': 30, 'font-style': 'italic' }, NRAIZ[0]), sv('text', { y: R0 + 20, 'font-size': 19 }, NRAIZ));
  g.append(r);
  AB.R = R0 + maxd * T;
  if (AB.sel) (AB.celdas[AB.sel] || []).forEach(o => o.c.classList.add('sel'));
  if (encajar) encajaAbanico();
}
function encajaAbanico() {
  const R = AB.R;
  if (AB.vert) AB.lz.encaja(-R * .2 - 12, -R, R, R, [118, 10, 158, 10]);
  else AB.lz.encaja(-R, -R, R, R * Math.sin(11 * Math.PI / 180) + R0 + 30, [96, 60, 96, 60]);
  AB.lz.st.min = AB.lz.st.k * .6;
}
function iniciaArbol() {
  const svg = $('#abanico'), tip = $('#tip');
  AB.lz = lienzo(svg, $('#gAbanico'), st => { const o = $('#zAb'); if (o) o.textContent = Math.round(st.k * 100) + '%'; });
  pintaAbanico(true);
  const pulsa = t => {
    const h = t.closest('.herm'), q = t.closest('.hueco.q'), c = t.closest('.celda');
    if (h) h.dataset.h ? abrePersona(h.dataset.h) : abrePersona(h.dataset.p, 'Familia');
    else if (q) abreHueco(q.dataset.hijo, +q.dataset.es);
    else if (c) abrePersona(c.dataset.p);
    return h || q || c;
  };
  svg.addEventListener('click', e => { pulsa(e.target); });
  svg.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && pulsa(e.target)) e.preventDefault(); });
  svg.addEventListener('pointermove', e => {
    const c = e.pointerType === 'mouse' && e.target.closest('.herm,.hueco.q,.celda');
    if (!c) return tip.hidden = true;
    tip.hidden = false; tip.textContent = c.dataset.t || (c.dataset.p === RAIZ ? NRAIZ : P[c.dataset.p].n.split(',')[0]); tip.style.left = e.clientX + 'px'; tip.style.top = e.clientY + 'px';
  });
  svg.addEventListener('pointerleave', () => tip.hidden = true);
  addEventListener('resize', () => { if (vista !== 'arbol') return; if (AB.vert !== (innerWidth < 760)) pintaAbanico(true); else encajaAbanico(); });
}
function marcaSel(id) {
  $$('.celda.sel').forEach(c => c.classList.remove('sel')); AB.sel = id;
  if (id) (AB.celdas[id] || []).forEach(o => o.c.classList.add('sel'));
}
function muestraEnArbol(id) {
  if (!P[id] || !P[id].arbol) return;
  const otra = vista !== 'arbol'; ir('arbol'); if (otra && innerWidth >= 760) abrePersona(id);
  const d = prof[id] || 0; let repinta = false;
  if (d > AB.gens) { AB.gens = d; repinta = true; }
  if (P[id].seg === 'h' && !AB.pistas) { AB.pistas = true; repinta = true; }
  if (repinta) { pintaAbanico(false); controles(); }
  marcaSel(id);
  const o = (AB.celdas[id] || [])[0]; if (!o) return;
  const k = Math.max(AB.lz.st.k, innerWidth < 760 ? .8 : 1.05), r = $('#abanico').getBoundingClientRect();
  const hueco = innerWidth < 760 || $('#ficha').hidden ? 0 : $('#ficha').offsetWidth;
  AB.lz.st.k = k; AB.lz.st.x = (r.width - hueco) / 2 - o.x * k; AB.lz.st.y = r.height / 2 - o.y * k; AB.lz.aplica();
  if (innerWidth < 760) cierraFicha();
}

// ---------- Ficha de persona ----------
const ficha = $('#ficha');
function cierraFicha() { ficha.hidden = true; ficha.replaceChildren(); marcaSel(null); $$('.marca.sel').forEach(m => m.classList.remove('sel')); }
function cabezaFicha() { return el('button', { class: 'cierra', 'aria-label': 'Cerrar', onclick: cierraFicha }, ic('cerrar')); }
const filaPersona = (id, sub) => { const p = P[id]; return el('li', {}, el('button', { class: 'fila', onclick: () => abrePersona(id) }, inic(p), el('span', {}, el('b', {}, id === RAIZ ? NRAIZ : p.arbol ? p.n.split(',')[0] : p.n), el('small', {}, sub || parentesco(id) || p.of || '')), ic('der'))); };
const filaLibre = t => el('li', {}, el('div', { class: 'fila' }, el('span', { class: 'inic' }, t[0]), el('span', {}, el('b', {}, t))));
const filaDe = x => P[x] ? filaPersona(x) : filaLibre(x);
const enlaceHistoria = h => el('a', { class: 'enlace-h', href: '#historia/' + h.id }, h.t, el('small', {}, [h.a, h.l].filter(Boolean).join(' · ')));
function fuenteDe(e) { return el('div', { class: 'fuente', html: e.fu + (e.u.length ? ' · ' + e.u.map((u, i) => `<a target="_blank" rel="noopener" href="${u}">${e.u.length > 1 ? 'enlace ' + (i + 1) : 'ver la fuente'}</a>`).join(' · ') : '') }); }
function abreHueco(hijo, es) {
  const p = P[hijo]; if (!p) return; marcaSel(null);
  llena(ficha, cabezaFicha(),
    el('div', { class: 'cabeza' }, el('span', { class: 'inic g' }, '?'), el('div', {}, el('h2', {}, `${es ? 'Madre' : 'Padre'} de ${p.n.split(',')[0].replace(/^La /, 'la ')}`), el('div', { class: 'sub' }, 'Aún no se sabe quién fue'))),
    el('p', { class: 'rel' }, 'En los papeles que hemos visto no sale su nombre. Si alguien de la familia lo recuerda, o guarda un papel donde aparezca, este es su sitio en el árbol.'),
    el('h3', {}, esMujer(hijo) ? 'Su hija' : 'Su hijo'), el('ul', { class: 'lista-p' }, filaPersona(hijo)),
    D.falta && el('a', { class: 'enlace-h', href: '#historia/cap-falta' }, 'Lo que queda por saber', el('small', {}, 'Los misterios sin resolver y qué papel haría falta')));
  ficha.hidden = false; ficha.scrollTop = 0;
}
function abrePersona(id, pestana) {
  const p = P[id]; if (!p) return;
  if (vista === 'arbol') marcaSel(id);
  const evs = evDe(id).sort((a, b) => a.y - b.y), docs = docDe(id), hs = p.h.map(h => HI[h]).filter(Boolean);
  const pareja = (hijos[id] || []).map(h => [P[h].padre, P[h].madre].find(x => x && x !== id)).filter((x, i, a) => x && a.indexOf(x) === i);
  const sub = [parentesco(id), p.of, p.dato].filter(Boolean).join(' · ');
  const cuerpo = el('div', {});
  const pes = {
    Historia: () => [
      p.bio && el('p', { class: 'rel' }, p.bio),
      p.arbol && p.seg && id !== RAIZ && el('span', { class: 'sello ' + p.seg }, SEG[p.seg]),
      hs.length && [el('h3', {}, 'Sus historias'), hs.map(enlaceHistoria)],
      docs.length && [el('h3', {}, 'Documentos', el('small', {}, docs.length + (docs.length === 1 ? ' imagen' : ' imágenes'))),
        el('div', { class: 'tira' }, docs.map(d => el('button', { 'aria-label': d.t, onclick: () => abreVisor(d.id, docs.map(x => x.id)) }, el('img', { src: d.m, alt: '', loading: 'lazy' }))))],
      evs.length && [el('h3', {}, 'Su vida, año a año', el('small', {}, evs.length + ' apuntes')),
        el('ul', { class: 'vida' }, evs.map(e => el('li', {}, el('div', { class: 'f' }, [e.f, e.l[0]].filter(Boolean).join(' · ')), el('div', { class: 't', html: e.tx }), e.dud && el('span', { class: 'duda' }, 'sin confirmar'))))]
    ],
    Familia: () => [
      (p.padre || p.madre) && [el('h3', {}, 'Padres'), el('ul', { class: 'lista-p' }, [p.padre, p.madre].filter(x => x && P[x]).map(x => filaPersona(x, [esMujer(x) ? 'Madre' : 'Padre', SEG[P[x].seg]].join(' · '))))],
      pareja.length && [el('h3', {}, id === RAIZ ? '' : 'Pareja'), el('ul', { class: 'lista-p' }, pareja.map(x => filaPersona(x)))],
      (hijos[id] || []).length && [el('h3', {}, 'Hijos'), el('ul', { class: 'lista-p' }, [...new Set(hijos[id].flatMap(x => [x, ...(P[x].herm || [])]))].map(filaDe))],
      (p.herm || []).length && [el('h3', {}, 'Hermanos'), el('ul', { class: 'lista-p' }, p.herm.map(filaDe))],
      p.mas && [el('h3', {}, 'Más de la familia'), el('p', { class: 'rel' }, p.mas)]
    ],
    Fuentes: () => evs.length ? el('ul', { class: 'vida' }, evs.map(e => el('li', {}, el('div', { class: 'f' }, e.f), el('div', { class: 't', html: e.tx }), fuenteDe(e)))) : null,
    Notas: () => p.arbol && id !== RAIZ ? [el('h3', {}, 'Qué seguridad tiene'), el('span', { class: 'sello ' + p.seg }, SEG[p.seg]),
      el('p', { class: 'rel', style: 'margin-top:.8rem' }, p.seg === 's' ? 'Su sitio en el árbol sale de un documento: una partida, un índice de bautismos o una declaración firmada.' : p.seg === 'p' ? 'Hay indicios fuertes, pero falta el papel que lo diga. En el árbol sale rayado.' : 'Es una pista: lo dice un árbol hecho por otra persona, o encaja por nombres y fechas. No está comprobado. En el árbol sale solo con el contorno.')] : null
  };
  const con = Object.entries(pes).map(([n, f]) => [n, [f()].flat(4).filter(Boolean)]).filter(([, k]) => k.length);
  const i0 = Math.max(0, con.findIndex(([n]) => n === pestana));
  const pest = el('div', { class: 'pest', role: 'tablist' }, con.map(([n], i) => el('button', { role: 'tab', 'aria-selected': i === i0, onclick: e => { $$('button', pest).forEach(b => b.setAttribute('aria-selected', b === e.currentTarget)); cuerpo.replaceChildren(...con[i][1]); } }, n)));
  if (con.length) cuerpo.replaceChildren(...con[i0][1]);
  llena(ficha, cabezaFicha(),
    el('div', { class: 'cabeza' }, inic(p, true), el('div', {}, el('h2', {}, id === RAIZ ? NRAIZ : p.n), sub && el('div', { class: 'sub' }, sub))),
    p.arbol && id !== RAIZ && el('button', { class: 'boton', onclick: () => muestraEnArbol(id) }, ic('arbol'), 'Mostrar en el árbol'),
    con.length > 1 && pest, cuerpo);
  ficha.hidden = false; ficha.scrollTop = 0;
}

// ---------- Documentos ----------
const DC = { modo: 'galeria', tipo: '', hecho: false };
const ALBUM = D.album && D.album.iframe ? { id: 'album', tipo: 'foto', anio: null, lugar: '', credito: '', personas: [], ...D.album } : null;
if (ALBUM) DOC.album = ALBUM;
function gruposDocs() {
  const gs = D.capitulos.map(c => ({ t: c.corto, docs: D.docs.filter(d => d.historia && HI[d.historia] && HI[d.historia].cap === c.n) }));
  const ya = new Set(gs.flatMap(g => g.docs.map(d => d.id)));
  for (const g of D.grupos) gs.push({ t: g.t, docs: g.docs.map(i => DOC[i]).filter(d => !ya.has(d.id)) });
  const sin = D.docs.filter(d => !gs.some(g => g.docs.includes(d)));
  if (sin.length) gs[gs.length - 1].docs.push(...sin);
  return gs.map(g => ({ t: g.t, docs: g.docs.filter(d => !DC.tipo || d.tipo === DC.tipo) })).filter(g => g.docs.length);
}
function pintaDocs() {
  const v = $('#v-documentos'), gs = gruposDocs(), orden = gs.flatMap(g => g.docs.map(d => d.id));
  const abre = id => abreVisor(id, orden);
  if (DC.modo === 'galeria') {
    v.replaceChildren(el('div', { class: 'galeria' },
      !DC.tipo && ALBUM && el('button', { class: 'album', onclick: () => abreVisor('album', ['album']) }, el('div', {}, el('h2', {}, ALBUM.t), el('p', {}, ALBUM.pie)), el('span', { class: 'boton' }, 'Ver las fotos')),
      gs.map(g => [el('h3', {}, g.t), el('div', { class: 'mesa' }, g.docs.map(d => el('button', { class: 'pieza', onclick: () => abre(d.id) }, el('img', { src: d.m, alt: d.t, loading: 'lazy', width: d.w, height: d.h }), el('span', {}, d.t + (d.anio ? ' · ' + d.anio : '')))))]),
      !DC.tipo && (D.museos || []).length && [el('h3', {}, 'En otros museos'), el('div', { class: 'museos' },
        D.once && el('figure', {}, el('a', { href: D.once.u, target: '_blank', rel: 'noopener' }, el('img', { src: D.once.src, alt: D.once.pie, loading: 'lazy', referrerpolicy: 'no-referrer' })), el('figcaption', {}, D.once.pie)),
        el('ul', {}, D.museos.map(m => el('li', {}, el('a', { href: m.u, target: '_blank', rel: 'noopener' }, el('span', {}, el('b', {}, m.t), el('small', {}, m.a + ' · ' + m.m)), ic('fuera'))))))]));
  } else {
    v.replaceChildren(el('div', { class: 'indice' }, gs.map(g => [el('h3', {}, g.t), g.docs.map(d => el('button', { class: 'fila', onclick: () => abre(d.id) }, el('img', { src: d.m, alt: '', loading: 'lazy' }), el('span', {}, el('b', {}, d.t), el('small', {}, [({ foto: 'Foto', impreso: 'Impreso', manuscrito: 'Manuscrito' })[d.tipo], d.lugar, d.credito].filter(Boolean).join(' · '))), el('em', {}, d.anio || '')))])));
  }
}

// ---------- Visor ----------
const visor = $('#visor'); const VS = { lista: [], i: 0, z: 1 };
function abreVisor(id, lista) { VS.lista = lista && lista.includes(id) ? lista : [id]; VS.i = VS.lista.indexOf(id); pintaVisor(); if (!visor.open) visor.showModal(); }
function pasoVisor(n) { const m = VS.lista.length; VS.i = (VS.i + n + m) % m; pintaVisor(); }
function pintaVisor() {
  const d = DOC[VS.lista[VS.i]], n = VS.lista.length, c4 = x => String(x).padStart(4, '0'); VS.z = 1;
  const h = d.historia && HI[d.historia], rel = h ? h.docs.filter(x => x !== d.id).map(x => DOC[x]) : [];
  const cita = (d.pie.match(/«[^»]{12,}»/) || [])[0];
  const lz = el('div', { class: 'v-lienzo' });
  let img = null;
  if (d.iframe) lz.append(innerWidth < 760 ? el('a', { class: 'boton', style: 'width:auto;padding-inline:1.6rem', href: d.iframe, target: '_blank', rel: 'noopener' }, 'Abrir las fotos') : el('iframe', { src: d.iframe + '#view=FitH', title: d.t }));
  else {
    img = el('img', { src: d.f, alt: d.t });
    const pon = z => { VS.z = z; if (z === 1) { lz.classList.remove('amp'); img.style.width = ''; } else { lz.classList.add('amp'); img.style.width = Math.round(Math.min(d.w, 2200) * z / 2.2 + lz.clientWidth * .55 * z) / 1 + 'px'; } $('#zVi').textContent = Math.round(z * 100) + '%'; };
    img.addEventListener('click', () => pon(VS.z === 1 ? 2 : 1)); lz._pon = pon;
  }
  if (n > 1) lz.append(el('button', { class: 'v-ic v-flecha a', 'aria-label': 'Anterior', onclick: () => pasoVisor(-1), style: 'position:fixed;left:1.2rem' }, ic('izq')));
  if (img) lz.append(img);
  const panel = el('aside', { class: 'v-panel' },
    el('div', { class: 'clase' }, [({ foto: 'Foto', impreso: 'Impreso', manuscrito: 'Manuscrito' })[d.tipo], d.anio].filter(Boolean).join(' · ')),
    el('h2', {}, d.t), d.pie && el('p', {}, d.pie),
    el('div', { class: 'v-filas' },
      d.anio && el('div', {}, ic('punto'), 'Año ' + d.anio), d.lugar && el('div', {}, ic('punto'), d.lugar),
      d.personas.filter(x => P[x]).map(x => el('button', { onclick: () => { visor.close(); abrePersona(x); } }, ic('punto'), x === RAIZ ? NRAIZ : P[x].n.split(',')[0])),
      h && el('a', { href: '#historia/' + h.id, onclick: () => visor.close() }, ic('hoja'), 'Leer la historia · ' + h.t),
      rel.slice(0, 5).map(r => el('button', { onclick: () => abreVisor(r.id, VS.lista.includes(r.id) ? VS.lista : h.docs) }, ic('hoja'), 'Comparar · ' + r.t)),
      d.iframe && el('a', { href: d.iframe, target: '_blank', rel: 'noopener' }, ic('fuera'), 'Abrir en otra pestaña')),
    d.credito && [el('h3', {}, 'De dónde sale'), el('div', { class: 'origen' }, d.credito)]);
  visor.replaceChildren(
    el('div', { class: 'v-arriba' }, el('span', { class: 'v-cuenta' }, c4(VS.i + 1), el('b', {}, '/'), c4(n)),
      !d.iframe && el('a', { class: 'v-ic', href: d.f, target: '_blank', 'aria-label': 'Abrir la imagen aparte' }, ic('fuera')),
      el('button', { class: 'v-ic', 'aria-label': 'Ficha', 'aria-pressed': !visor.classList.contains('sin-panel'), onclick: e => { visor.classList.toggle('sin-panel'); e.currentTarget.setAttribute('aria-pressed', !visor.classList.contains('sin-panel')); } }, ic('info')),
      el('button', { class: 'v-ic', 'aria-label': 'Cerrar', onclick: () => visor.close() }, ic('cerrar'))),
    lz, panel,
    el('div', { class: 'v-pie' }, el('div', {}, el('div', { class: 'v-tit' }, d.t), el('div', { class: 'v-meta' }, [d.anio, d.lugar, d.credito].filter(Boolean).join(' · '))),
      img && el('div', { class: 'pildora zoom' }, el('button', { 'aria-label': 'Alejar', onclick: () => lz._pon(Math.max(1, VS.z - .5)) }, ic('menos')), el('output', { id: 'zVi' }, '100%'), el('button', { 'aria-label': 'Acercar', onclick: () => lz._pon(Math.min(4, VS.z + .5)) }, ic('mas')))));
  if (n > 1) visor.append(el('button', { class: 'v-ic v-sig', 'aria-label': 'Siguiente', onclick: () => pasoVisor(1), style: `position:fixed;top:50%;translate:0 -50%;right:${visor.classList.contains('sin-panel') || innerWidth < 760 ? '1.2rem' : 'calc(min(27rem,38vw) + 2.4rem)'}` }, ic('der')));
}
visor.addEventListener('keydown', e => { if (e.key === 'ArrowRight') pasoVisor(1); if (e.key === 'ArrowLeft') pasoVisor(-1); });

// ---------- Cronología ----------
const CR = { modo: 'historias' };
function gente(ids) {
  ids = ids.filter(x => P[x]); if (!ids.length) return null;
  const ver = ids.slice(0, 3);
  return el('div', { class: 'gente' }, el('span', { class: 'pila' }, ver.map(x => inic(P[x]))),
    ver.map((x, i) => [el('button', { onclick: () => abrePersona(x) }, x === RAIZ ? NRAIZ : nombreCorto(P[x])), i < ver.length - 1 ? ',' : '']), ids.length > 3 && el('span', { style: 'color:var(--tinta-3)' }, `y ${ids.length - 3} más`));
}
function pintaCrono() {
  const v = $('#v-cronologia'); let antes = null;
  const anio = y => { const r = y === antes; antes = y; return el('div', { class: 'anio' + (r ? ' rep' : '') }, y || ''); };
  if (CR.modo === 'historias') {
    const hs = [...D.historias].sort((a, b) => a.y - b.y);
    v.replaceChildren(el('div', { class: 'crono' }, hs.map(h => {
      const d = h.docs.length && DOC[h.docs[0]];
      return el('div', { class: 'suceso' }, anio(h.y), el('div', { class: 'nudo' }),
        d ? el('button', { class: 'mini', 'aria-label': d.t, onclick: () => abreVisor(d.id, h.docs) }, el('img', { src: d.m, alt: '', loading: 'lazy' })) : el('a', { class: 'mini vacia', href: '#historia/' + h.id, 'aria-hidden': 'true', tabindex: -1 }, ic('hoja')),
        el('div', { class: 'txt' }, el('h3', {}, el('a', { href: '#historia/' + h.id }, h.t)), el('p', {}, h.d), gente(h.p)));
    })));
  } else {
    v.replaceChildren(el('div', { class: 'crono' }, D.eventos.map(e => el('div', { class: 'suceso todo' }, anio(e.y), el('div', { class: 'nudo' }),
      el('div', { class: 'txt' }, el('div', { class: 'fecha' }, [e.f, e.l.join(', ')].filter(Boolean).join(' · ')), el('p', { html: e.tx + (e.dud ? ' <span class="duda">sin confirmar</span>' : '') }), fuenteDe(e), gente(e.p))))));
  }
  v.scrollTop = 0;
}

// ---------- Lugares ----------
const MP = { lz: null, a0: AMIN, a1: AMAX, sel: null, grupos: [] };
const evLugar = l => D.eventos.filter(e => e.l.includes(l.n) && e.y >= MP.a0 && e.y <= MP.a1);
function iniciaMapa() {
  const g = $('#gMapa'), M = D.mapa;
  g.append(sv('path', { class: 'm-borde', d: M.bordes }), sv('path', { class: 'm-front', d: M.frontera }), ...M.rios.map(r => sv('path', { class: 'm-rio', d: r.d })), ...M.rios.filter(r => r.x).map(r => sv('text', { class: 'm-rion', x: r.x, y: r.y }, r.n)), ...M.rotulos.map(r => sv('text', { class: 'm-rot', x: r.x, y: r.y }, r.t)), sv('g', { id: 'gMarcas' }));
  MP.lz = lienzo($('#mapa'), g, st => { const o = $('#zMa'); if (o) o.textContent = Math.round(st.k * 100) + '%'; $('#mapa').classList.toggle('lejos', st.k < .55); clearTimeout(MP.t); MP.t = setTimeout(pintaMarcas, 30); pintaMarcas(true); });
  MP.lz.st.min = .08; MP.lz.st.max = 14;
  const cerca = D.lugares.filter(l => l.x != null && (!M.cerca || M.cerca.includes(l.id)));
  const xs = cerca.map(l => l.x), ys = cerca.map(l => l.y);
  if (cerca.length) MP.lz.encaja(Math.min(...xs) - 20, Math.min(...ys) - 20, Math.max(...xs) + 20, Math.max(...ys) + 20, innerWidth < 760 ? [150, 50, 170, 50] : [130, 160, 130, 160]);
  else { MP.lz.encaja(0, 0, M.w, M.h); g.append(sv('text', { class: 'm-rot', x: M.w / 2, y: M.h / 2, style: 'font-size:16px;letter-spacing:0' }, 'Ningún lugar tiene coordenadas todavía')); }
  $('#mapa').addEventListener('click', e => { const m = e.target.closest('.marca'); if (m) abreLugar(m.dataset.l); });
}
function pintaMarcas(soloMover) {
  const gm = $('#gMarcas'), k = MP.lz.st.k;
  if (soloMover === true) { $$('.marca', gm).forEach(m => m.setAttribute('transform', `translate(${m.dataset.x} ${m.dataset.y}) scale(${1 / k})`)); return; }
  const ls = D.lugares.filter(l => l.x != null).map(l => ({ l, n: evLugar(l).length })).filter(o => o.n || o.l.nac.length).sort((a, b) => b.n - a.n);
  const grupos = [];
  for (const o of ls) { const gq = grupos.find(q => Math.hypot((q.x - o.l.x) * k, (q.y - o.l.y) * k) < 62); if (gq) { gq.n += o.n; gq.otros.push(o.l); } else grupos.push({ x: o.l.x, y: o.l.y, n: o.n, l: o.l, otros: [] }); }
  MP.grupos = grupos;
  gm.replaceChildren(...grupos.map(q => {
    const r = q.n ? Math.min(19, 9 + Math.sqrt(q.n) * .9) : 5;
    return sv('g', { class: 'marca' + (MP.sel === q.l.id ? ' sel' : ''), 'data-l': q.l.id, 'data-x': q.x, 'data-y': q.y, transform: `translate(${q.x} ${q.y}) scale(${1 / k})`, tabindex: 0, role: 'button', 'aria-label': q.l.n },
      sv('circle', { r }), q.n ? sv('text', { class: 'n' }, q.n) : null, sv('text', { class: 'l', y: r + 17 }, q.l.n + (q.otros.length ? ` y ${q.otros.length} más` : '')));
  }));
}
function abreLugar(id) {
  const l = LU[id]; if (!l) return; MP.sel = id; pintaMarcas();
  const q = MP.grupos.find(x => x.l.id === id), evs = evLugar(l).sort((a, b) => a.y - b.y), ys = evs.map(e => e.y).filter(Boolean);
  const gentes = [...new Set(evs.flatMap(e => e.p).concat(l.nac).filter(x => P[x]))];
  const imgs = D.docs.filter(d => d.lugar && d.lugar.includes(l.n.split(' ')[0]));
  const lista = el('ul', { class: 'vida' });
  const pinta = t => { const n = norm(t); const sel = evs.filter(e => !n || norm(e.f + ' ' + sinHtml(e.tx) + ' ' + e.p.map(x => P[x] ? P[x].n : '').join(' ')).includes(n)); lista.replaceChildren(...sel.map(e => el('li', {}, el('div', { class: 'f' }, e.f), el('div', { class: 't', html: e.tx }), fuenteDe(e)))); cuenta.textContent = n ? `${sel.length} de ${evs.length}` : ''; };
  const cuenta = el('small', {});
  llena(ficha, cabezaFicha(),
    q && q.otros.length ? el('div', { class: 'sub', style: 'margin-bottom:.6rem' }, 'Al lado: ', q.otros.map((o, i) => [el('button', { style: 'text-decoration:underline', onclick: () => abreLugar(o.id) }, o.n), i < q.otros.length - 1 ? ', ' : ''])) : null,
    el('h2', { style: 'font-size:2.3rem;margin-top:.4rem' }, l.n),
    el('div', { class: 'sub', style: 'font-size:.95rem;color:var(--tinta)' }, [l.cuando, ys.length && `${Math.min(...ys)} – ${Math.max(...ys)}`].filter(Boolean).join(' · ')),
    el('div', { class: 'cuenta-l' }, [`${gentes.length} personas`, `${evs.length} acontecimientos`, imgs.length && `${imgs.length} imágenes`].filter(Boolean).join(' · ')),
    l.foto && el('button', { class: 'l-foto', 'aria-label': DOC[l.foto].t, onclick: () => abreVisor(l.foto, imgs.length ? imgs.map(d => d.id) : [l.foto]) }, el('img', { src: DOC[l.foto].m, alt: '' })),
    l.t && el('p', { class: 'rel', style: 'margin-top:1rem' }, l.t),
    l.nac.length && [el('h3', {}, 'Nacieron aquí'), el('ul', { class: 'lista-p' }, l.nac.map(x => filaPersona(x, [parentesco(x), P[x].dato].filter(Boolean).join(' · '))))],
    l.bodas.length && [el('h3', {}, 'Se casaron aquí'), el('ul', { class: 'vida' }, l.bodas.map(b => el('li', {}, el('div', { class: 'f' }, b.a), el('div', { class: 't' }, b.p.map((x, i) => [el('button', { style: 'text-decoration:underline', onclick: () => abrePersona(x) }, P[x].n.split(',')[0]), i ? '' : ' y '])))))],
    evs.length && [el('h3', {}, 'Lo que pasó aquí', cuenta), el('label', { class: 'filtro' }, ic('lupa'), el('input', { type: 'search', placeholder: 'Filtra por nombre, año o palabra', 'aria-label': 'Filtrar', oninput: e => pinta(e.target.value) })), lista]);
  pinta(''); ficha.hidden = false; ficha.scrollTop = 0;
}

// ---------- Historia ----------
function pintaHistoria() {
  const v = $('#v-historia'), port = D.portadilla && DOC[D.portadilla.doc];
  const marcas = el('nav', { class: 'marcas', 'aria-label': 'Capítulos' });
  const libro = el('div', { class: 'libro' }, el('h1', {}, D.titulo),
    D.entrada && el('p', { class: 'entra' }, D.entrada),
    port && el('figure', { class: 'lam portadilla', 'data-doc': port.id }, el('img', { src: port.f, alt: port.t }), el('figcaption', {}, D.portadilla.pie || port.t)));
  for (const c of D.capitulos) {
    libro.append(el('hr'), el('div', { class: 'cap', id: 'cap-' + c.n }, el('span', { class: 'ante' }, [c.donde, c.cuando].join(' · ')), el('h2', {}, c.t)));
    marcas.append(el('a', { class: 'c', href: '#historia/cap-' + c.n, 'data-t': c.t, 'aria-label': c.t }));
    if (c.html) libro.append(el('div', { html: c.html }));
    for (const id of c.historias) {
      const h = HI[id], intro = h.t === c.t;
      libro.append(el('article', { id: 'h-' + h.id, 'data-cap': 'cap-' + c.n }, !intro && el('h3', {}, h.t), !intro && el('div', { class: 'donde' }, [h.l, h.a].filter(Boolean).join(' · ')), el('div', { html: h.html }), gente(h.p)));
    }
  }
  if (D.falta) {
    libro.append(el('hr'), el('div', { class: 'cap', id: 'cap-falta' }, el('span', { class: 'ante' }, 'Pendiente'), el('h2', {}, 'Lo que queda por saber')), el('article', { id: 'h-falta', 'data-cap': 'cap-falta', html: D.falta }));
    marcas.append(el('a', { class: 'c', href: '#historia/cap-falta', 'data-t': 'Lo que queda por saber', 'aria-label': 'Lo que queda por saber' }));
  }
  v.replaceChildren(marcas, libro);
  v.addEventListener('click', e => { const f = e.target.closest('figure[data-doc]'); if (f) { const a = f.closest('article'); abreVisor(f.dataset.doc, a ? $$('figure[data-doc]', a).map(x => x.dataset.doc) : [f.dataset.doc]); } });
  const tip = $('#tip');
  marcas.addEventListener('pointerover', e => { const a = e.target.closest('a'); if (!a) return; const r = a.getBoundingClientRect(); tip.hidden = false; tip.textContent = a.dataset.t; tip.style.left = r.right + 14 + 'px'; tip.style.top = r.top + r.height / 2 + 'px'; tip.style.transform = 'translate(0,-50%)'; });
  marcas.addEventListener('pointerout', () => { tip.hidden = true; tip.style.transform = ''; });
  const io = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { const id = e.target.id.replace(/^h-/, ''); const ar = e.target.closest('article'), cap = e.target.classList.contains('cap') ? e.target.id : ar && ar.dataset.cap; if (cap) $$('a', marcas).forEach(a => a.classList.toggle('aqui', a.getAttribute('href') === '#historia/' + cap)); } }, { root: v, rootMargin: '-20% 0px -65% 0px' });
  $$('article,.cap', libro).forEach(a => io.observe(a));
}

// ---------- Buscador ----------
const bus = $('#buscador');
function abreBuscador() {
  const res = el('div', { class: 'res' }), inp = el('input', { type: 'search', placeholder: 'Busca una persona, un pueblo, un año…', 'aria-label': 'Buscar', autocomplete: 'off' });
  const va = f => { bus.close(); f(); };
  const pinta = () => {
    const q = norm(inp.value.trim()); if (q.length < 2) return res.replaceChildren(el('div', { class: 'nada' }, 'Escribe un nombre, un pueblo o un año.'));
    const g = [
      ['Personas', D.personas.filter(p => p.id !== RAIZ && norm(p.n + ' ' + p.of).includes(q)).slice(0, 6).map(p => el('button', { class: 'fila', onclick: () => va(() => abrePersona(p.id)) }, inic(p), el('span', {}, el('b', {}, p.n), el('small', {}, parentesco(p.id) || p.bio.slice(0, 70)))))],
      ['Historias', D.historias.filter(h => norm(h.t + ' ' + h.texto).includes(q)).slice(0, 6).map(h => el('button', { class: 'fila', onclick: () => va(() => location.hash = '#historia/' + h.id) }, el('span', {}, el('b', {}, h.t), el('small', {}, [h.a, h.l].filter(Boolean).join(' · ')))))],
      ['Lugares', D.lugares.filter(l => norm(l.n).includes(q)).map(l => el('button', { class: 'fila', onclick: () => va(() => { ir('lugares'); abreLugar(l.id); }) }, el('span', {}, el('b', {}, l.n), el('small', {}, l.cuando))))],
      ['Documentos', D.docs.filter(d => norm(d.t + ' ' + d.pie).includes(q)).slice(0, 5).map(d => el('button', { class: 'fila', onclick: () => va(() => abreVisor(d.id)) }, el('span', {}, el('b', {}, d.t), el('small', {}, [d.anio, d.credito].filter(Boolean).join(' · ')))))],
      ['Año a año', D.eventos.filter(e => norm(e.f + ' ' + sinHtml(e.tx)).includes(q)).slice(0, 8).map(e => el('button', { class: 'fila', onclick: () => va(() => e.p[0] ? abrePersona(e.p[0]) : (CR.modo = 'todo', ir('cronologia'), pintaCrono(), controles())) }, el('span', {}, el('b', { style: 'font-weight:400' }, sinHtml(e.tx).slice(0, 110) + '…'), el('small', {}, e.f))))]
    ].filter(([, k]) => k.length);
    res.replaceChildren(...(g.length ? g.flatMap(([t, k]) => [el('h4', {}, t), ...k]) : [el('div', { class: 'nada' }, 'Nada con esas letras.')]));
  };
  inp.addEventListener('input', pinta);
  inp.addEventListener('keydown', e => { if (e.key === 'Enter') { const b = $('.fila', res); if (b) b.click(); } });
  bus.replaceChildren(el('label', { class: 'filtro' }, ic('lupa'), inp), res); pinta(); bus.showModal();
  bus.addEventListener('click', e => { if (e.target === bus) bus.close(); }, { once: true });
}
$('#bBuscar').addEventListener('click', abreBuscador);
addEventListener('keydown', e => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); abreBuscador(); } if (e.key === 'Escape' && !ficha.hidden && !visor.open && !bus.open) cierraFicha(); });
if (/Mac/.test(navigator.platform)) $('#bBuscar kbd').textContent = '⌘K';

// ---------- Menú del título ----------
const menu = $('#menu');
$('#bTitulo').addEventListener('click', e => {
  menu.hidden = !menu.hidden; e.currentTarget.setAttribute('aria-expanded', !menu.hidden);
  if (!menu.hidden && !menu.firstChild) menu.append(
    el('h4', {}, 'Cómo leer el árbol'),
    el('p', {}, NRAIZ + ' está en el centro. Cada anillo es una generación más atrás. A la izquierda, la familia de su padre; a la derecha, la de su madre.'),
    el('ul', {}, Object.entries(D.ramas).map(([k, n]) => el('li', {}, el('span', { class: 'muestra', style: `background:var(--${k})` }), n)),
      el('li', {}, el('span', { class: 'muestra', style: 'background:repeating-linear-gradient(45deg,var(--r1) 0 3px,#eef3ec 3px 6px)' }), 'Rayado: probable, falta el papel'),
      el('li', {}, el('span', { class: 'muestra', style: 'border:1.5px dashed var(--tinta-3)' }), 'Solo contorno: una pista, sin comprobar'),
      el('li', {}, el('span', { class: 'muestra', style: 'background:var(--hundido)' }), 'Gris con «?»: padres que aún no se conocen. Se puede pulsar'),
      el('li', {}, el('span', { class: 'muestra', style: 'background:var(--herm)' }), 'Franja ocre: los hermanos de cada antepasado, uno por tesela'),
      el('li', {}, el('span', { class: 'muestra', style: 'border:1.5px dashed var(--herm-f)' }), 'Tesela a rayas: hermano probable, falta el papel')),
    D.falta && el('a', { href: '#historia/cap-falta', onclick: () => menu.hidden = true }, 'Lo que queda por saber'));
});
addEventListener('pointerdown', e => { if (!menu.hidden && !e.target.closest('#menu,#bTitulo')) { menu.hidden = true; $('#bTitulo').setAttribute('aria-expanded', false); } });

// ---------- Controles de cada vista ----------
function controles() {
  const c = $('#controles'), centro = $('#centro');
  const seg = (ops, val, al) => el('div', { class: 'pildora seg' }, ops.map(([v, t]) => el('button', { 'aria-pressed': v === val, onclick: () => al(v) }, t)));
  const selec = (ops, val, al, lbl) => el('label', { class: 'pildora' }, el('select', { 'aria-label': lbl, onchange: e => al(e.target.value) }, ops.map(([v, t]) => el('option', { value: v, selected: String(v) === String(val) }, t))));
  centro.replaceChildren(); c.replaceChildren();
  if (vista === 'arbol') {
    centro.append(el('div', { class: 'pildora leyenda' }, Object.entries(D.ramas).map(([k, n]) => el('span', {}, el('b', { style: `background:var(--${k})` }), n))));
    c.append(selec([3, 4, 5, 6, 7, 8, 9].map(n => [n, n + ' generaciones']), AB.gens, v => { AB.gens = +v; pintaAbanico(true); }, 'Generaciones'),
      el('button', { class: 'pildora conmuta', 'aria-pressed': AB.pistas, onclick: e => { AB.pistas = !AB.pistas; e.currentTarget.setAttribute('aria-pressed', AB.pistas); pintaAbanico(true); } }, 'Pistas', el('i')),
      el('button', { class: 'pildora conmuta', 'aria-pressed': AB.herm, onclick: e => { AB.herm = !AB.herm; e.currentTarget.setAttribute('aria-pressed', AB.herm); pintaAbanico(false); } }, el('b', { style: 'width:.8rem;height:.8rem;border-radius:.18rem;background:var(--herm);flex:none' }), 'Hermanos', el('i')),
      pildoraZoom(() => AB.lz, 'zAb'), botonPantalla());
    AB.lz && AB.lz.aplica();
  } else if (vista === 'documentos') {
    centro.append(seg([['galeria', 'Galería'], ['indice', 'Índice']], DC.modo, v => { DC.modo = v; pintaDocs(); controles(); }));
    c.append(selec([['', 'Todo'], ['foto', 'Fotos'], ['impreso', 'Periódicos e impresos'], ['manuscrito', 'Manuscritos']], DC.tipo, v => { DC.tipo = v; pintaDocs(); }, 'Qué enseñar'), botonPantalla());
  } else if (vista === 'cronologia') {
    centro.append(seg([['historias', 'Historias'], ['todo', 'Año a año']], CR.modo, v => { CR.modo = v; pintaCrono(); controles(); }));
    c.append(botonPantalla());
  } else if (vista === 'lugares') {
    const out = el('output', {}, `${MP.a0} – ${MP.a1}`);
    const cambia = () => { let a = +r0.value, b = +r1.value; if (a > b) [a, b] = [b, a]; MP.a0 = a; MP.a1 = b; out.textContent = `${a} – ${b}`; pintaMarcas(); if (MP.sel && !ficha.hidden) abreLugar(MP.sel); };
    const r0 = el('input', { type: 'range', min: AMIN, max: AMAX, value: MP.a0, 'aria-label': 'Desde el año', oninput: cambia }), r1 = el('input', { type: 'range', min: AMIN, max: AMAX, value: MP.a1, 'aria-label': 'Hasta el año', oninput: cambia });
    c.append(el('div', { class: 'pildora anios' }, out, el('div', { class: 'doble' }, r0, r1)), pildoraZoom(() => MP.lz, 'zMa'), botonPantalla());
    MP.lz && MP.lz.aplica();
  } else if (vista === 'historia') {
    c.append(el('button', { class: 'pildora', onclick: () => print() }, ic('bajar'), 'Descargar'));
  }
}

// ---------- Rutas ----------
let vista = null; const hecho = {};
function ir(v) { if (vista !== v) { location.hash = '#' + v; ruta(); } }
function ruta() {
  const [v0, par] = decodeURIComponent(location.hash.slice(1)).split('/');
  const v = ['arbol', 'documentos', 'cronologia', 'lugares', 'historia'].includes(v0) ? v0 : 'arbol';
  const cambia = v !== vista; vista = v;
  if (cambia) {
    $$('.vista').forEach(s => s.classList.toggle('activa', s.id === 'v-' + v));
    $$('#vistas a').forEach(a => a.getAttribute('href') === '#' + v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
    if (!ficha.hidden) cierraFicha();
    MP.sel = null;
    if (!hecho[v]) { hecho[v] = true; ({ arbol: iniciaArbol, documentos: pintaDocs, cronologia: pintaCrono, lugares: iniciaMapa, historia: pintaHistoria })[v](); }
    controles(); menu.hidden = true;
  }
  if (v === 'historia') { const o = par && ($('#h-' + CSS.escape(par)) || $('#' + CSS.escape(par))); if (o) o.scrollIntoView({ block: 'start' }); else if (cambia) $('#v-historia').scrollTop = 0; if (innerWidth < 760 || par) cierraFicha(); }
  if (v === 'documentos' && par && DOC[par]) abreVisor(par);
  if (v === 'lugares' && par && LU[par]) abreLugar(par);
  if (v === 'arbol' && par && P[par]) { muestraEnArbol(par); abrePersona(par); }
}
document.title = D.titulo; $('#bTitulo span').textContent = D.titulo;
addEventListener('hashchange', ruta);
ruta();
})();

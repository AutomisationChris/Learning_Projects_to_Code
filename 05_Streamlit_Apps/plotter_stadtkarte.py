"""Start mit: python -m streamlit run plotter_stadtkarte.py"""
 
import streamlit as st
import streamlit.components.v1 as components
 
 
 
 
KARTE = """
<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>
body { margin: 0; font-family: system-ui, sans-serif; }
#workspace { display: grid; grid-template-columns: minmax(185px, 250px) minmax(0, 1fr);
  gap: 14px; align-items: start; }
#canvas { position: relative; height: 660px; overflow: hidden; }
#controls { max-height: 660px; overflow-y: auto; }
@media (max-width: 550px) {
  #workspace { grid-template-columns: 1fr; }
  #controls { max-height: none; }
  #canvas { height: 480px; }
}
.handle { position: absolute; z-index: 490; transform: translate(-50%, -50%);
  color: #382015; background: #fff3e9; border: 2px solid #ee7832;
  width: 29px; height: 29px; border-radius: 50%; touch-action: none; }
#drag-center { cursor: move; }
#drag-size { cursor: nwse-resize; }
 
#map { position: absolute; inset: 0; background: #e8eee8; }
#controls { display: flex; flex-direction: column; gap: 7px; padding: 0 4px; }
#controls label { font-size: 13px; font-weight: 600; }
#controls h2 { font-size: 17px; margin: 5px 0 0; }
#controls small { color: #526055; }
#custom-size { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }
#custom-size[hidden] { display: none; }
#custom-size input { width: 100%; box-sizing: border-box; }
#plot-area { font-weight: 700; }
#drawing { display: grid; gap: 7px; }
#drawing label { display: flex; align-items: center; gap: 6px; }
#drawing input[type="number"] { width: 70px; }
#drawing p { margin: 0; font-size: 13px; }
#drawing .layer-row { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
#drawing .layer-row label { flex: 1; }
#drawing input[type="color"] { width: 40px; height: 26px; padding: 1px; cursor: pointer; }
#drawing select { width: 100%; box-sizing: border-box; }
#drawing .hatch-row { display: grid; grid-template-columns: 1fr 1fr; gap: 5px;
  margin: -2px 0 2px 22px; }
#drawing .hatch-row .hatch-type { grid-column: 1 / -1; }
#drawing input:disabled { opacity: .5; }
#drawing .hatch-row label { flex-direction: column; align-items: stretch; gap: 2px;
  font-weight: 400; font-size: 12px; }
#drawing .hatch-row input[type="number"] { width: 100%; box-sizing: border-box; }
 
#controls input, #controls select, #controls button {
  font: inherit; padding: 5px 7px; border: 1px solid #aeb8b1; border-radius: 5px;
}
#bounds { width: 100%; box-sizing: border-box; }
#notice { font-size: 13px; margin: 0; }
#frame { position: absolute; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 450; }
#status {
  position: absolute; left: 12px; bottom: 28px; z-index: 500;
  background: #fff; color: #17241d; padding: 7px 10px; border-radius: 6px;
  font-size: 13px; pointer-events: none;
}
</style>
</head>
<body>
<div id="workspace">
<aside id="controls" aria-label="Plot-Einstellungen">
  <h2>Plotformat</h2>
  <label for="paper">Format</label>
  <select id="paper">
    <option value="card">Karte</option><option>A5</option><option>A4</option>
    <option>A3</option><option>A2</option><option value="custom">Benutzerdefiniert</option>
  </select>
  <label for="orientation">Ausrichtung</label>
  <select id="orientation"><option>Querformat</option><option>Hochformat</option></select>
  <div id="custom-size" hidden>
    <label>Breite (mm)<input type="number" id="width" min="1" value="150"></label>
    <label>Höhe (mm)<input type="number" id="height" min="1" value="100"></label>
  </div>
  <label for="shape">Form</label>
  <select id="shape"><option>Rechteck</option><option>Abgerundet</option>
    <option>Kreis</option><option>Quadrat</option><option>Hexagon</option></select>
  <label for="rotation">Kartendrehung · <output id="degrees">0°</output></label>
  <input type="range" id="rotation" min="0" max="359" value="0">
  <div id="plot-area"></div>
  <small>Benötigte Plotfläche · Breite × Höhe</small>
  <h2>Kartenausschnitt</h2>
  <input id="bounds" placeholder="West, Süd, Ost, Nord" aria-label="Kartengrenzen">
  <button id="copy">Grenzen kopieren</button>
  <button id="paste">Grenzen einfügen</button>
  <button id="move" title="Auf eingegebene Grenzen zentrieren, Zoom beibehalten">Zu Grenzen verschieben</button>
  <button id="fit">Sichtbare Karte einpassen</button>
  <button id="show">Rahmen auf Karte zeigen</button>
  <p id="notice" role="status"></p>
  <h2>Maßstab</h2>
  <label for="preset">Voreinstellung</label>
  <select id="preset">
    <option value="">Maßstab wählen …</option>
    <option value="5000">1:5.000</option><option value="10000">1:10.000</option>
    <option value="14286">1:14.286</option><option value="25000">1:25.000</option>
    <option value="50000">1:50.000</option>
  </select>
  <button id="scale-from-map">Maßstab aus Karte</button>
  <section id="drawing" aria-labelledby="drawing-heading">
    <h2 id="drawing-heading">Zeichnung</h2>
    <p>Kartendaten · OpenStreetMap</p>
    <label for="paper-margin">Papierrand (mm)
      <input id="paper-margin" type="number" min="0" step="any" value="0">
    </label>
    <div class="layer-row">
      <label><input id="draw-border" type="checkbox"> Umrandung zeichnen</label>
      <input id="color-border" type="color" value="#222222" aria-label="Farbe Umrandung">
    </div>
    <p id="drawing-area"></p>
    <label><input id="clean-roads" type="checkbox" checked disabled> Straßennetz vereinfachen (noch ohne Funktion)</label>
    <label><input id="satellite-cover" type="checkbox" disabled> Landnutzung aus Satellitendaten ergänzen (noch ohne Funktion)</label>
    <label><input id="clear-bridges" type="checkbox" checked disabled> Wasserschraffur an Brücken aussparen (noch ohne Funktion)</label>
    <small>Diese drei Optionen sind deaktiviert: Sie sind für spätere Schritte vorgemerkt und wirken noch nicht auf die SVG.</small>
    <h2>SVG-Ebenen</h2>
    <label for="palette">Farbschema</label>
    <select id="palette">
      <option value="standard" selected>Standard (vier Stifte)</option>
      <option value="mono">Ein Stift (Schwarz)</option>
      <option value="sepia">Sepia</option>
      <option value="contrast">Kräftig (Rot, Blau, Grün, Schwarz)</option>
      <option value="custom">Eigene Farben</option>
    </select>
    <div class="layer-row">
      <label><input id="layer-roads" type="checkbox" checked> Straßen und Wege</label>
      <input id="color-roads" type="color" value="#222222" aria-label="Farbe Straßen und Wege">
    </div>
    <div class="layer-row">
      <label><input id="layer-buildings" type="checkbox"> Gebäude</label>
      <input id="color-buildings" type="color" value="#8c5749" aria-label="Farbe Gebäude">
    </div>
    <div class="hatch-row">
      <label class="hatch-type" for="hatch-type-buildings">Schraffur
        <select id="hatch-type-buildings">
          <option value="lines" selected>Linien</option>
          <option value="cross">Kreuzschraffur</option>
          <option value="none">Keine (nur Kontur)</option>
        </select>
      </label>
      <label for="hatch-spacing-buildings">Abstand (mm)
        <input id="hatch-spacing-buildings" type="number" min="0.1" step="any" value="2">
      </label>
      <label for="hatch-angle-buildings">Winkel (°)
        <input id="hatch-angle-buildings" type="number" step="any" value="45">
      </label>
    </div>
    <div class="layer-row">
      <label><input id="layer-water" type="checkbox" checked> Wasser</label>
      <input id="color-water" type="color" value="#256db0" aria-label="Farbe Wasser">
    </div>
    <div class="hatch-row">
      <label class="hatch-type" for="hatch-type-water">Schraffur
        <select id="hatch-type-water">
          <option value="lines" selected>Linien</option>
          <option value="cross">Kreuzschraffur</option>
          <option value="none">Keine (nur Kontur)</option>
        </select>
      </label>
      <label for="hatch-spacing-water">Abstand (mm)
        <input id="hatch-spacing-water" type="number" min="0.1" step="any" value="2">
      </label>
      <label for="hatch-angle-water">Winkel (°)
        <input id="hatch-angle-water" type="number" step="any" value="45">
      </label>
    </div>
    <div class="layer-row">
      <label><input id="layer-green" type="checkbox"> Grünflächen</label>
      <input id="color-green" type="color" value="#477840" aria-label="Farbe Grünflächen">
    </div>
    <div class="hatch-row">
      <label class="hatch-type" for="hatch-type-green">Schraffur
        <select id="hatch-type-green">
          <option value="lines" selected>Linien</option>
          <option value="cross">Kreuzschraffur</option>
          <option value="none">Keine (nur Kontur)</option>
        </select>
      </label>
      <label for="hatch-spacing-green">Abstand (mm)
        <input id="hatch-spacing-green" type="number" min="0.1" step="any" value="2">
      </label>
      <label for="hatch-angle-green">Winkel (°)
        <input id="hatch-angle-green" type="number" step="any" value="45">
      </label>
    </div>
    <small>Schraffur nur für Flächen. Straßen und Flussmittellinien bleiben Linien. Jede Ebene bekommt eine Strichfarbe, also einen Stift.</small>
    <button id="export-svg" type="button">SVG exportieren</button>
    <p id="export-status" role="status" aria-live="polite"></p>
    <a id="download-svg" download="stadtkarte.svg" hidden>SVG herunterladen</a>
    <details id="svg-source" hidden>
      <summary>SVG-Quelltext zum Kopieren</summary>
      <textarea id="svg-text" aria-label="SVG-Quelltext" rows="4" readonly></textarea>
    </details>
  </section>
</aside>
<div id="canvas">
<div id="map" aria-label="Karte zur Auswahl des Motivs"></div>
<svg id="frame" aria-hidden="true">
  <defs>
    <g id="outline"></g>
    <mask id="shade">
      <rect width="100%" height="100%" fill="white"/>
      <use href="#outline" fill="black"/>
    </mask>
  </defs>
  <rect width="100%" height="100%" fill="#14251b" opacity=".34" mask="url(#shade)"/>
  <use href="#outline" fill="none" stroke="#ee7832" stroke-width="2"/>
  <use id="border-preview" href="#outline" fill="none" stroke="#182521" stroke-width="1"
    visibility="hidden"/>
</svg>
<button type="button" class="handle" id="drag-center" aria-label="Rahmen verschieben" title="Rahmen verschieben">✥</button>
<button type="button" class="handle" id="drag-size" aria-label="Rahmen vergrößern oder verkleinern" title="Rahmen vergrößern oder verkleinern">↘</button>
<div id="status">Karte wird geladen …</div>
</div>
</div>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
const format = {width: 150, height: 100, shape: "Rechteck", rotation: 0};
const control = id => document.getElementById(id);
const status = document.getElementById("status");
const outline = document.getElementById("outline");
const viewKey = "plotter-stadtkarte-view-v1";
 
function startMap() {
  let view = { center: [51.7606, 14.3346], zoom: 15 };
  try {
    const saved = JSON.parse(localStorage.getItem(viewKey));
    if (saved && Array.isArray(saved.center) && Number.isFinite(saved.zoom)) {
      view = saved;
    }
  } catch {
    // Die Karte bleibt auch ohne Browser-Speicher bedienbar.
  }
 
  const map = L.map("map", { zoomSnap: 0, zoomDelta: 0.5 }).setView(view.center, view.zoom);
  const tiles = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).addTo(map);
  let tileError = false;
  let selection;
  // Position and scale in Leaflet's zoom-0 projection. Zooming the map
  // changes their screen position only.
  let selectionCenter = view.selectionCenter ? L.latLng(view.selectionCenter) : map.getCenter();
  let worldScale = view.worldScale;
  const centerHandle = control("drag-center");
  const sizeHandle = control("drag-size");
  const boundsInput = document.getElementById("bounds");
  const notice = document.getElementById("notice");
  const preset = document.getElementById("preset");
  const decimals = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 3 });
 
  function shapePolygon(shape, width, height) {
    const x = width / 2;
    const y = height / 2;
    if (shape === "Kreis" || shape === "Hexagon") {
      const count = shape === "Kreis" ? 144 : 6;
      return Array.from({length: count}, (_, i) => {
        const angle = 2 * Math.PI * i / count;
        return [x * Math.cos(angle), x * Math.sin(angle)];
      });
    }
    if (shape === "Abgerundet") {
      const r = Math.min(width, height) * 0.12;
      return [[x-r,y-r],[-x+r,y-r],[-x+r,-y+r],[x-r,-y+r]].flatMap(([cx,cy], i) =>
        Array.from({length: 13}, (_, j) => {
          const angle = (i + j / 12) * Math.PI / 2;
          return [cx + r * Math.cos(angle), cy + r * Math.sin(angle)];
        })
      );
    }
    return [[-x, -y], [x, -y], [x, y], [-x, y]];
  }
 
  function scaleFromMap() {
    const size = map.getSize();
    const angle = format.rotation * Math.PI / 180;
    const cos = Math.abs(Math.cos(angle));
    const sin = Math.abs(Math.sin(angle));
    const width = format.width * cos + format.height * sin;
    const height = format.width * sin + format.height * cos;
    return Math.min(size.x * 0.76 / width, size.y * 0.75 / height) / 2 ** map.getZoom();
  }
 
  function updateFrame() {
    const angle = format.rotation * Math.PI / 180;
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const zoomFactor = 2 ** map.getZoom();
    if (!(worldScale > 0)) worldScale = scaleFromMap();
    const scale = worldScale * zoomFactor;
    const width = format.width * scale;
    const height = format.height * scale;
    const side = Math.min(width, height);
    const squareShape = ["Kreis", "Quadrat", "Hexagon"].includes(format.shape);
    let shape;
    if (format.shape === "Kreis") {
      shape = '<circle r="' + side / 2 + '"/>';
    } else if (format.shape === "Hexagon") {
      const points = Array.from({length: 6}, (_, i) => {
        const a = i * Math.PI / 3;
        return [side / 2 * Math.cos(a), side / 2 * Math.sin(a)].join(",");
      });
      shape = '<polygon points="' + points.join(" ") + '"/>';
    } else {
      const w = squareShape ? side : width;
      const h = squareShape ? side : height;
      const radius = format.shape === "Abgerundet" ? side * 0.12 : 0;
      shape = '<rect x="' + -w / 2 + '" y="' + -h / 2 + '" width="' + w +
        '" height="' + h + '" rx="' + radius + '"/>';
    }
    const center = map.latLngToContainerPoint(selectionCenter);
    outline.setAttribute("transform", "translate(" + center.x + " " + center.y +
      ") rotate(" + format.rotation + ")");
    outline.innerHTML = shape;
 
    // Measure against the selection's projected coordinates, independent
    // of viewport zoom and Leaflet's rounding to screen pixels.
    const worldCenter = map.project(selectionCenter, 0);
    const shortSideMm = Math.min(format.width, format.height);
    const widthMm = squareShape ? shortSideMm : format.width;
    const heightMm = format.shape === "Hexagon" ? shortSideMm * Math.sqrt(3) / 2 :
      squareShape ? shortSideMm : format.height;
    const project = (x, y) => map.unproject(worldCenter.add([
      worldScale * (x * cos - y * sin), worldScale * (x * sin + y * cos)
    ]), 0);
    const w = widthMm * scale;
    const h = heightMm * scale;
    const groundWidth = map.distance(project(-widthMm / 2, 0), project(widthMm / 2, 0));
    const groundHeight = map.distance(project(0, -heightMm / 2), project(0, heightMm / 2));
    const ratio = groundWidth * 1000 / widthMm;
    const meters = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 0 });
    const outlinePoints = shapePolygon(format.shape, widthMm, heightMm);
    const bbox = L.latLngBounds(outlinePoints.map(([x, y]) => project(x, y)));
    const factor = {Kreis: Math.PI / 4, Hexagon: 0.75,
      Abgerundet: 1 - (4 - Math.PI) * (shortSideMm * 0.12) ** 2 / (widthMm * heightMm)}[format.shape] ?? 1;
    const area = groundWidth * groundHeight * factor / 1e6;
    const coord = selectionCenter;
    function place(handle, x, y) {
      handle.style.left = (center.x + x * cos - y * sin) + "px";
      handle.style.top = (center.y + x * sin + y * cos) + "px";
    }
    place(centerHandle, 0, 0);
    const gripX = w / 2;
    const gripY = ["Kreis", "Hexagon"].includes(format.shape) ? 0 : h / 2;
    place(sizeHandle, gripX, gripY);
    selection = {bbox, ratio, widthMm, heightMm};
    const diameter = format.shape === "Kreis" ? " · Ø " + meters.format(groundWidth) + " m" : "";
    status.textContent = tileError ? "Kartenkacheln konnten nicht vollständig geladen werden." :
      meters.format(groundWidth) + " × " + meters.format(groundHeight) + " m" + diameter +
      " · ca. " + decimals.format(area) + " km² · " + coord.lat.toFixed(5) + ", " +
      coord.lng.toFixed(5) + " · 1:" + meters.format(ratio) + " · " +
      decimals.format(1000 / ratio) + " mm/m";
  }
 
  function parseBounds(raw) {
    const values = raw.trim().split(/[ ,;]+/).map(Number);
    const [west, south, east, north] = values;
    if (values.length !== 4 || !values.every(Number.isFinite) ||
        west < -180 || east > 180 || south < -85 || north > 85 ||
        west >= east || south >= north) {
      throw new Error("Vier Werte eingeben: West, Süd, Ost, Nord. Dezimalstellen mit Punkt.");
    }
    return L.latLngBounds([south, west], [north, east]);
  }
 
  function fitInFrame(bounds) {
    // Look at projected corners in the axes of the rotated drawing.
    const corners = [
      bounds.getNorthWest(), bounds.getNorthEast(),
      bounds.getSouthEast(), bounds.getSouthWest()
    ].map(point => map.project(point, 0));
    const a = format.rotation * Math.PI / 180;
    const u = corners.map(p => p.x * Math.cos(a) + p.y * Math.sin(a));
    const v = corners.map(p => -p.x * Math.sin(a) + p.y * Math.cos(a));
    const dx = Math.max(...u) - Math.min(...u);
    const dy = Math.max(...v) - Math.min(...v);
    // Fitting to the inscribed rectangle keeps all corners inside curved shapes.
    const margin = {Kreis: Math.SQRT1_2, Hexagon: 0.7, Abgerundet: 0.85}[format.shape] ?? 1;
    worldScale = Math.max(dx / selection.widthMm, dy / selection.heightMm) / margin;
    selectionCenter = map.unproject(corners[0].add(corners[2]).divideBy(2), 0);
    commitSelection();
  }
 
  document.getElementById("copy").onclick = async () => {
    boundsInput.value = selection.bbox.toBBoxString().split(",")
      .map(value => Number(value).toFixed(7)).join(", ");
    boundsInput.select();
    try {
      await navigator.clipboard.writeText(boundsInput.value);
      notice.textContent = "Kartengrenzen kopiert.";
    } catch {
      notice.textContent = "Kartengrenzen im Feld markiert. Mit Strg+C kopieren.";
    }
  };
 
  document.getElementById("paste").onclick = async () => {
    try {
      if (!boundsInput.value.trim()) {
        try {
          boundsInput.value = await navigator.clipboard.readText();
        } catch {
          boundsInput.focus();
          notice.textContent = "Kartengrenzen mit Strg+V ins Feld einfügen.";
          return;
        }
      }
      fitInFrame(parseBounds(boundsInput.value));
      showSelection();
      notice.textContent = "Kartengrenzen eingepasst.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };
 
  document.getElementById("move").onclick = () => {
    try {
      selectionCenter = parseBounds(boundsInput.value).getCenter();
      commitSelection();
      map.panTo(selectionCenter);
      notice.textContent = "Ausschnitt auf die eingegebenen Grenzen zentriert.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };
 
  document.getElementById("fit").onclick = () => {
    fitInFrame(map.getBounds());
    notice.textContent = "Die bisher sichtbare Karte liegt jetzt im Auswahlrahmen.";
  };
 
  function saveView() {
    const center = map.getCenter();
    try {
      localStorage.setItem(viewKey, JSON.stringify({
        center: [center.lat, center.lng], zoom: map.getZoom(),
        selectionCenter: [selectionCenter.lat, selectionCenter.lng], worldScale,
        settings: Object.fromEntries(settingIds.map(id => {
          const field = control(id);
          return [id, field.type === "checkbox" ? field.checked : field.value];
        }))
      }));
    } catch {
      // The map stays usable when browser storage is unavailable.
    }
  }
 
  function commitSelection() {
    updateFrame();
    saveView();
  }
 
  function showSelection() {
    map.fitBounds(selection.bbox, { padding: [40, 40] });
  }
  control("show").onclick = showSelection;
 
  control("scale-from-map").onclick = () => {
    worldScale = scaleFromMap();
    selectionCenter = map.getCenter();
    preset.value = "";
    commitSelection();
    notice.textContent = "Rahmengröße und Maßstab aus der aktuellen Kartenansicht übernommen.";
  };
 
  preset.onchange = () => {
    if (!preset.value) return;
    worldScale *= Number(preset.value) / selection.ratio;
    commitSelection();
    showSelection();
  };
 
  function updateFormat() {
    const sizes = {card: [100, 150], A5: [148, 210], A4: [210, 297],
      A3: [297, 420], A2: [420, 594]};
    const paper = control("paper").value;
    const custom = paper === "custom";
    control("custom-size").hidden = !custom;
    control("orientation").disabled = custom;
    let [width, height] = custom
      ? [control("width").valueAsNumber, control("height").valueAsNumber] : sizes[paper];
    if (!custom && control("orientation").value === "Querformat") [width, height] = [height, width];
    if (!(width >= 1 && height >= 1)) return;
    const marginField = control("paper-margin");
    // Reserve at least 1 mm of drawable width and height in every format.
    const maxMargin = (Math.min(width, height) - 1) / 2;
    marginField.max = String(maxMargin);
    const margin = Math.min(maxMargin, Math.max(0, marginField.valueAsNumber || 0));
    if (marginField.value !== "" && marginField.valueAsNumber !== margin) {
      marginField.value = String(margin);
    }
    const drawingWidth = width - 2 * margin;
    const drawingHeight = height - 2 * margin;
    control("drawing-area").textContent = "Zeichenfläche innerhalb des Rands: " +
      decimals.format(drawingWidth) + " × " + decimals.format(drawingHeight) + " mm";
    Object.assign(format, {paperWidth: width, paperHeight: height,
      width: drawingWidth, height: drawingHeight, shape: control("shape").value,
      rotation: Number(control("rotation").value)});
    control("degrees").textContent = format.rotation + "°";
    control("plot-area").textContent = decimals.format(width) + " × " +
      decimals.format(height) + " mm";
    preset.value = "";
    commitSelection();
  }
 
  // Clip actual line segments, since plotter software may ignore SVG masks.
  function clipSegment(a, b, polygon) {
    let enter = 0;
    let leave = 1;
    const dx = b[0] - a[0];
    const dy = b[1] - a[1];
    for (let i = 0; i < polygon.length; i++) {
      const [x, y] = polygon[i];
      const next = polygon[(i + 1) % polygon.length];
      const ex = next[0] - x;
      const ey = next[1] - y;
      const offset = ex * (a[1] - y) - ey * (a[0] - x);
      const slope = ex * dy - ey * dx;
      if (Math.abs(slope) < 1e-10) {
        if (offset < -1e-10) return null;
        continue;
      }
      const t = -offset / slope;
      if (slope > 0) enter = Math.max(enter, t);
      else leave = Math.min(leave, t);
      if (leave - enter <= 1e-10) return null;
    }
    return [[a[0] + enter * dx, a[1] + enter * dy],
      [a[0] + leave * dx, a[1] + leave * dy]];
  }
 
  const layerStyles = {
    roads: {label: "Straßen und Wege", color: "#222222"},
    buildings: {label: "Gebäude", color: "#8c5749"},
    water: {label: "Wasser", color: "#256db0"},
    green: {label: "Grünflächen", color: "#477840"}
  };
 
  function lineToPath(points, polygon, onPaper) {
    let commands = "";
    let last = "";
    for (let i = 1; i < points.length; i++) {
      const a = points[i - 1];
      const b = points[i];
      const clipped = a && b ? clipSegment(a, b, polygon) : null;
      if (!clipped) {
        last = "";
        continue;
      }
      const [start, end] = clipped.map(onPaper);
      if (start === end) continue;
      if (start !== last) commands += "M" + start;
      commands += "L" + end;
      last = end;
    }
    return commands;
  }
 
  function hatchPaths(rings, polygon, onPaper, spacing, degrees = 45) {
    // Intersect parallel scan lines with all rings using the even-odd rule,
    // so inner rings (courtyards, islands) stay free. The angle is measured
    // in SVG coordinates (y points down): 0° = horizontal, 45° = the former
    // diagonal from top left to bottom right.
    const a = degrees * Math.PI / 180;
    const cos = Math.cos(a);
    const sin = Math.sin(a);
    const rotate = ([x, y]) => [x * cos + y * sin, -x * sin + y * cos];
    const restore = (u, v) => [u * cos - v * sin, u * sin + v * cos];
    const rows = rings.map(ring => ring.map(rotate));
    const frameLimits = polygon.map(point => rotate(point)[1]);
    let min = Infinity;
    let max = -Infinity;
    for (const ring of rows) {
      for (const [, v] of ring) {
        min = Math.min(min, v);
        max = Math.max(max, v);
      }
    }
    const first = Math.ceil(Math.max(min, Math.min(...frameLimits)) / spacing);
    const last = Math.floor(Math.min(max, Math.max(...frameLimits)) / spacing);
    const paths = [];
    for (let row = first; row <= last; row++) {
      const v = row * spacing;
      const crossings = [];
      for (const ring of rows) {
        for (let i = 1; i < ring.length; i++) {
          const [u1, v1] = ring[i - 1];
          const [u2, v2] = ring[i];
          if ((v1 > v) !== (v2 > v)) crossings.push(u1 + (u2 - u1) * (v - v1) / (v2 - v1));
        }
      }
      crossings.sort((p, q) => p - q);
      for (let i = 0; i + 1 < crossings.length; i += 2) {
        const start = restore(crossings[i], v);
        const end = restore(crossings[i + 1], v);
        const segment = clipSegment(start, end, polygon);
        if (!segment) continue;
        const [from, to] = segment.map(onPaper);
        if (from !== to) paths.push("M" + from + "L" + to);
      }
    }
    return paths;
  }
 
  function layersToSvg(layers, geometry) {
    const {paperWidth, paperHeight, polygon, onPaper, project, drawBorder, hatch, colors = {}} = geometry;
    let count = 0;
    const groups = [];
    const group = (id, label, color, paths) =>
      '<g id="' + id + '" inkscape:groupmode="layer" inkscape:label="' + label + '">' +
      paths.map(d => '<path d="' + d + '" fill="none" stroke="' + color +
        '" stroke-width="0.2"/>').join("") + '</g>';
 
    for (const [id, {lines, areas}] of Object.entries(layers)) {
      const label = layerStyles[id].label;
      const color = colors[id] ?? layerStyles[id].color;
      const paths = lines.map(line => lineToPath(line.map(project), polygon, onPaper)).filter(Boolean);
      for (const area of areas) {
        const rings = area.map(ring => ring.map(project));
        if (rings.some(ring => ring.some(point => !point))) continue;
        for (const ring of rings) {
          const outline = lineToPath(ring, polygon, onPaper);
          if (outline) paths.push(outline);
        }
        const setting = hatch[id];
        const type = setting?.type ?? "lines";
        if (setting && type !== "none") {
          paths.push(...hatchPaths(rings, polygon, onPaper, setting.spacing, setting.angle));
          if (type === "cross") {
            paths.push(...hatchPaths(rings, polygon, onPaper, setting.spacing, setting.angle + 90));
          }
        }
      }
      count += paths.length;
      groups.push(group(id, label, color, paths));
    }
    if (!count) return null;
    if (drawBorder) {
      groups.push(group("border", "Umrandung", colors.border ?? "#222222",
        ["M" + polygon.map(onPaper).join("L") + "Z"]));
    }
    const svg = '<svg xmlns="http://www.w3.org/2000/svg"' +
      ' xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"' +
      ' width="' + paperWidth + 'mm" height="' + paperHeight + 'mm" viewBox="0 0 ' +
      paperWidth + ' ' + paperHeight + '">' +
      '<!-- © OpenStreetMap contributors · https://www.openstreetmap.org/copyright -->' +
      groups.join("") + '</svg>';
    return {svg, count};
  }
 
  const layerFilters = {
    roads: [[["highway"], ["area", "!yes"]]],
    buildings: [[["building", "!no"]]],
    water: [[["natural", "water"]], [["waterway"]], [["landuse", "reservoir"]]],
    green: [
      [["leisure", "park"]], [["leisure", "garden"]], [["natural", "wood"]],
      [["landuse", "forest"]], [["landuse", "grass"]], [["landuse", "recreation_ground"]]
    ]
  };
 
  function tagsMatch(tags, id) {
    return layerFilters[id].some(filter => filter.every(([key, value]) => {
      if (value === undefined) return Object.hasOwn(tags, key);
      if (value.startsWith("!")) {
        return (key !== "building" || Object.hasOwn(tags, key)) &&
          tags[key] !== value.slice(1);
      }
      return tags[key] === value;
    }));
  }
 
  function samePoint(a, b) {
    return a && b && a[0] === b[0] && a[1] === b[1];
  }
 
  function joinRings(segments) {
    const remaining = segments.map(segment => segment.slice());
    const rings = [];
    while (remaining.length) {
      const ring = remaining.pop();
      while (!samePoint(ring[0], ring.at(-1))) {
        const end = ring.at(-1);
        const index = remaining.findIndex(line =>
          samePoint(end, line[0]) || samePoint(end, line.at(-1)));
        if (index < 0) return null;
        const [next] = remaining.splice(index, 1);
        if (!samePoint(end, next[0])) next.reverse();
        ring.push(...next.slice(1));
      }
      if (ring.length < 4) return null;
      rings.push(ring);
    }
    return rings;
  }
 
  function selectLayers(ways, relations, selectedLayers) {
    const layers = Object.fromEntries(selectedLayers.map(id => [id, {lines: [], areas: []}]));
    const assembledMembers = Object.fromEntries(selectedLayers.map(id => [id, new Set()]));
    for (const {tags, members} of relations) {
      if (tags?.type !== "multipolygon") continue;
      const matching = selectedLayers.filter(id => id !== "roads" && tagsMatch(tags, id));
      if (!matching.length || members.some(member => !member.geometry ||
          member.geometry.length < 2 || member.geometry.some(point => !point))) continue;
      const outer = joinRings(members.filter(member => member.role !== "inner").map(m => m.geometry));
      const inner = joinRings(members.filter(member => member.role === "inner").map(m => m.geometry));
      if (!outer?.length || !inner) continue;
      for (const id of matching) {
        layers[id].areas.push([...outer, ...inner]);
        for (const member of members) assembledMembers[id].add(member.ref);
      }
    }
    for (const {id: wayId, tags, geometry} of ways) {
      if (!tags || !Array.isArray(geometry) || geometry.length < 2) continue;
      const closed = geometry.length >= 4 && geometry.every(Boolean) &&
        samePoint(geometry[0], geometry.at(-1));
      for (const id of selectedLayers) {
        if (assembledMembers[id].has(wayId) || !tagsMatch(tags, id)) continue;
        const area = closed && tags.area !== "no" &&
          (id === "buildings" || id === "green" ||
            (id === "water" && (tags.natural === "water" || tags.landuse === "reservoir" ||
              tags.waterway === "riverbank" || tags.area === "yes")));
        if (area) layers[id].areas.push([geometry]);
        else layers[id].lines.push(geometry);
      }
    }
    return layers;
  }
 
  function parseLayers(text, selectedLayers) {
    if (text.trimStart().startsWith("<")) {
      const doc = new DOMParser().parseFromString(text, "text/xml");
      const osm = doc.documentElement;
      if (osm.localName !== "osm" || doc.querySelector("parsererror")) {
        throw new Error("Antwort ist keine OSM-Kartendatei.");
      }
      const nodes = new Map(Array.from(osm.querySelectorAll("node[id][lat][lon]"), node =>
        [node.getAttribute("id"), [
          Number(node.getAttribute("lat")), Number(node.getAttribute("lon"))
        ]]
      ));
      const readTags = element => Object.fromEntries(Array.from(element.querySelectorAll("tag"),
        tag => [tag.getAttribute("k"), tag.getAttribute("v")]));
      const ways = Array.from(osm.querySelectorAll("way"), way => ({
        id: way.getAttribute("id"),
        tags: readTags(way),
        geometry: Array.from(way.querySelectorAll("nd[ref]"),
          ref => nodes.get(ref.getAttribute("ref")))
      }));
      const byId = new Map(ways.map(way => [way.id, way.geometry]));
      const relations = Array.from(osm.querySelectorAll("relation"), relation => ({
        tags: readTags(relation),
        members: Array.from(relation.querySelectorAll('member[type="way"]'), member => {
          const ref = member.getAttribute("ref");
          return {ref, role: member.getAttribute("role"), geometry: byId.get(ref)};
        })
      }));
      return selectLayers(ways, relations, selectedLayers);
    }
    let data;
    try {
      data = JSON.parse(text);
    } catch {
      throw new Error("Antwort enthält weder Overpass-JSON noch OSM-XML.");
    }
    if (data?.remark || !Array.isArray(data?.elements)) {
      throw new Error("Overpass lieferte keine vollständigen Kartendaten.");
    }
    const coordinates = geometry => geometry?.map(point => point ? [point.lat, point.lon] : null);
    const ways = data.elements.filter(way => way?.type === "way" &&
      Array.isArray(way.geometry)).map(way => ({
        id: way.id, tags: way.tags, geometry: coordinates(way.geometry)
      }));
    const relations = data.elements.filter(item => item?.type === "relation" &&
      Array.isArray(item.members)).map(item => ({
        tags: item.tags,
        members: item.members.filter(member => member.type === "way").map(member => ({
          ref: member.ref, role: member.role, geometry: coordinates(member.geometry)
        }))
      }));
    return selectLayers(ways, relations, selectedLayers);
  }
 
  function overpassQuery(bounds, selectedLayers) {
    const selectors = selectedLayers.flatMap(id => layerFilters[id].map(filter => {
      const tags = filter.map(([key, value]) => {
        if (value === undefined) return '["' + key + '"]';
        if (value.startsWith("!")) {
          const present = key === "building" ? '["building"]' : "";
          return present + '["' + key + '"!="' + value.slice(1) + '"]';
        }
        return '["' + key + '"="' + value + '"]';
      }).join("");
      const bbox = "(" + bounds.join(",") + ");";
      return "way" + tags + bbox +
        (id === "roads" ? "" : 'relation["type"="multipolygon"]' + tags + bbox);
    }));
    return "[out:json][timeout:12];(" + selectors.join("") + ");out geom;";
  }
 
  function osmMapUrl([south, west, north, east]) {
    // Limit these queries to small excerpts on the main OSM API.
    if ((north - south) * (east - west) > 0.02) return null;
    return "https://api.openstreetmap.org/api/0.6/map?" +
      new URLSearchParams({bbox: [west, south, east, north].join(",")});
  }
 
  async function loadLayers(query, directUrl, selectedLayers, report) {
    const params = new URLSearchParams({data: query});
    const servers = [
      ["Overpass", "https://overpass-api.de/api/interpreter?" + params],
      ["Private.coffee", "https://overpass.private.coffee/api/interpreter?" + params]
    ];
    if (directUrl) servers.unshift(["OpenStreetMap", directUrl]);
    const errors = [];
    for (const [name, url] of servers) {
      report("Lade Kartenebenen · " + name + " …");
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 15000);
      try {
        const response = await fetch(url, {signal: controller.signal});
        if (!response.ok) throw new Error("HTTP " + response.status);
        return parseLayers(await response.text(), selectedLayers);
      } catch (error) {
        const detail = controller.signal.aborted ? "Zeitlimit" :
          error instanceof TypeError ? "Netzwerkzugriff fehlgeschlagen" : error.message;
        errors.push(name + ": " + detail);
      } finally {
        clearTimeout(timeout);
      }
    }
    throw new Error(errors.join(" · "));
  }
 
  const exportButton = control("export-svg");
  const downloadLink = control("download-svg");
  const svgSource = control("svg-source");
  const svgText = control("svg-text");
  const message = control("export-status");
  let downloadUrl;
  svgText.onclick = () => svgText.select();
  exportButton.onclick = async () => {
    downloadLink.hidden = true;
    svgSource.hidden = true;
    if (downloadUrl) {
      URL.revokeObjectURL(downloadUrl);
      downloadUrl = undefined;
    }
    if (!selection) {
      message.textContent = "Warte, bis die Karte und der Auswahlrahmen geladen sind.";
      return;
    }
    const selectedLayers = Object.keys(layerStyles).filter(id => control("layer-" + id).checked);
    if (!selectedLayers.length) {
      message.textContent = "Wähle mindestens eine SVG-Ebene.";
      return;
    }
    const box = selection.bbox;
    const bounds = [box.getSouth(), box.getWest(), box.getNorth(), box.getEast()];
    if (bounds[1] < -180 || bounds[3] > 180) {
      message.textContent = "Der Export unterstützt derzeit Ausschnitte zwischen −180° und 180° Länge.";
      return;
    }
    const hatch = {};
    for (const id of hatchLayers.filter(id => selectedLayers.includes(id))) {
      const type = control("hatch-type-" + id).value;
      const spacingField = control("hatch-spacing-" + id);
      const angleField = control("hatch-angle-" + id);
      const label = layerStyles[id].label;
      if (type === "none") {
        hatch[id] = {type};
        continue;
      }
      if (!Number.isFinite(spacingField.valueAsNumber) || !spacingField.checkValidity()) {
        message.textContent = "Gib für " + label + " einen Schraffurabstand ab 0,1 mm ein.";
        return;
      }
      if (!Number.isFinite(angleField.valueAsNumber)) {
        message.textContent = "Gib für " + label + " einen Schraffurwinkel in Grad ein.";
        return;
      }
      hatch[id] = {type, spacing: spacingField.valueAsNumber, angle: angleField.valueAsNumber};
    }
    const colors = Object.fromEntries(colorIds.map(id => [id, control("color-" + id).value]));
    const directUrl = osmMapUrl(bounds);
    const {paperWidth, paperHeight, shape, rotation} = format;
    const polygon = shapePolygon(shape, selection.widthMm, selection.heightMm);
    const center = map.project(selectionCenter, 0);
    const angle = rotation * Math.PI / 180;
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const scale = worldScale;
    const geometry = {
      paperWidth, paperHeight, polygon, hatch, colors, drawBorder: control("draw-border").checked,
      onPaper: ([x,y]) => (x + paperWidth / 2).toFixed(3) + " " + (y + paperHeight / 2).toFixed(3),
      project(coordinates) {
        if (!coordinates || !coordinates.every(Number.isFinite)) return null;
        const point = map.project(coordinates, 0);
        const x = (point.x - center.x) / scale;
        const y = (point.y - center.y) / scale;
        return [x * cos + y * sin, -x * sin + y * cos];
      }
    };
    exportButton.disabled = true;
    try {
      const query = overpassQuery(bounds, selectedLayers);
      const layers = await loadLayers(query, directUrl, selectedLayers,
        text => { message.textContent = text; });
      const result = layersToSvg(layers, geometry);
      if (!result) {
        message.textContent = "Keine Linien für die gewählten Ebenen im Ausschnitt gefunden.";
        return;
      }
      downloadUrl = URL.createObjectURL(new Blob([result.svg], {type: "image/svg+xml"}));
      downloadLink.href = downloadUrl;
      downloadLink.hidden = false;
      svgText.value = result.svg;
      svgSource.hidden = false;
      message.textContent = result.count + " Pfade in den gewählten Ebenen bereit.";
    } catch (error) {
      message.textContent = "Export fehlgeschlagen · " + error.message;
    } finally {
      exportButton.disabled = false;
    }
  };
 
  function bindHandle(handle, resize) {
    let drag;
    function point(event) {
      const area = document.getElementById("map").getBoundingClientRect();
      return L.point(event.clientX - area.left, event.clientY - area.top);
    }
    handle.onpointerdown = event => {
      if (event.button !== 0 || drag) return;
      const center = map.latLngToContainerPoint(selectionCenter);
      const pointer = point(event);
      drag = {id: event.pointerId, center, pointer, scale: worldScale};
      handle.setPointerCapture(event.pointerId);
      event.preventDefault();
    };
    handle.onpointermove = event => {
      if (!drag || drag.id !== event.pointerId) return;
      const pointer = point(event);
      if (resize) {
        const original = Math.max(1, drag.center.distanceTo(drag.pointer));
        worldScale = drag.scale * Math.max(14, drag.center.distanceTo(pointer)) / original;
        preset.value = "";
      } else {
        const projected = drag.center.add(pointer.subtract(drag.pointer));
        selectionCenter = map.containerPointToLatLng(projected);
      }
      updateFrame();
    };
    handle.onlostpointercapture = () => {
      drag = null;
      saveView();
    };
    handle.onkeydown = event => {
      const offsets = {ArrowLeft: [-5, 0], ArrowRight: [5, 0],
        ArrowUp: [0, -5], ArrowDown: [0, 5]};
      if (!(event.key in offsets)) return;
      event.preventDefault();
      if (resize) {
        worldScale *= ["ArrowLeft", "ArrowDown"].includes(event.key) ? 1 / 1.05 : 1.05;
        preset.value = "";
      } else {
        selectionCenter = map.containerPointToLatLng(
          map.latLngToContainerPoint(selectionCenter).add(offsets[event.key])
        );
      }
      commitSelection();
    };
  }
 
  const formatControls = ["paper", "orientation", "width", "height", "shape", "rotation", "paper-margin"];
  const hatchLayers = ["buildings", "water", "green"];
  const hatchControls = hatchLayers.flatMap(id =>
    ["hatch-type-" + id, "hatch-spacing-" + id, "hatch-angle-" + id]);
  const colorIds = [...Object.keys(layerStyles), "border"];
  const colorControls = ["palette", ...colorIds.map(id => "color-" + id)];
  const palettes = {
    standard: {roads: "#222222", buildings: "#8c5749", water: "#256db0", green: "#477840", border: "#222222"},
    mono: {roads: "#111111", buildings: "#111111", water: "#111111", green: "#111111", border: "#111111"},
    sepia: {roads: "#3b2a1e", buildings: "#7a4a2b", water: "#4f7185", green: "#7d7a3a", border: "#3b2a1e"},
    contrast: {roads: "#000000", buildings: "#d62828", water: "#0057b8", green: "#1f9d3a", border: "#000000"}
  };
  const drawingControls = ["draw-border", "clean-roads", "satellite-cover", "clear-bridges",
    ...Object.keys(layerStyles).map(id => "layer-" + id)];
  const settingIds = [...formatControls, ...hatchControls, ...colorControls, ...drawingControls];
 
  function syncHatchFields() {
    for (const id of hatchLayers) {
      const none = control("hatch-type-" + id).value === "none";
      control("hatch-spacing-" + id).disabled = none;
      control("hatch-angle-" + id).disabled = none;
    }
  }
 
  function updateDrawingOptions() {
    control("border-preview").setAttribute("visibility",
      control("draw-border").checked ? "visible" : "hidden");
    saveView();
  }
 
  for (const id of formatControls) {
    if (typeof view.settings?.[id] === "string") control(id).value = view.settings[id];
    control(id).addEventListener("input", updateFormat);
  }
  // Stand 20 saved one shared spacing: use it as the start value of every layer.
  const oldSpacing = view.settings?.["hatch-spacing"];
  for (const id of hatchControls) {
    const saved = view.settings?.[id];
    if (typeof saved === "string") control(id).value = saved;
    else if (id.startsWith("hatch-spacing-") && typeof oldSpacing === "string") {
      control(id).value = oldSpacing;
    }
    control(id).addEventListener("input", () => { syncHatchFields(); saveView(); });
  }
  for (const id of colorControls) {
    const saved = view.settings?.[id];
    if (typeof saved === "string") control(id).value = saved;
  }
  control("palette").addEventListener("input", () => {
    const palette = palettes[control("palette").value];
    if (palette) for (const id of colorIds) control("color-" + id).value = palette[id];
    saveView();
  });
  for (const id of colorIds) {
    control("color-" + id).addEventListener("input", () => {
      control("palette").value = "custom";
      saveView();
    });
  }
  for (const id of drawingControls) {
    if (typeof view.settings?.[id] === "boolean") control(id).checked = view.settings[id];
    control(id).addEventListener("change", updateDrawingOptions);
  }
  bindHandle(centerHandle, false);
  bindHandle(sizeHandle, true);
  tiles.on("loading", () => { tileError = false; });
  tiles.on("tileerror", () => { tileError = true; updateFrame(); });
  map.on("move zoom", updateFrame);
  map.on("moveend zoomend", saveView);
  new ResizeObserver(() => {
    map.invalidateSize({ pan: false });
    updateFrame();
  }).observe(document.getElementById("map"));
  syncHatchFields();
  updateFormat();
  updateDrawingOptions();
}
 
if (typeof L === "undefined") {
  status.textContent = "Die Kartenbibliothek konnte nicht geladen werden.";
} else {
  startMap();
}
</script>
</body>
</html>
"""
 
 
def main():
    st.set_page_config(page_title="Stadtkarte für den Stiftplotter", layout="wide")
    st.title("Stadtkarte für den Stiftplotter")
    st.caption("Kartenzoom ändert die Ansicht. Ziehe die Griffe, um den Rahmen zu verschieben oder seine Größe zu ändern.")
    st.caption("App-Stand 22 · Kartenbasis v9")
    components.html(KARTE, height=720, scrolling=True)
 
 
if __name__ == "__main__":
    main()
 

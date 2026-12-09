"""Start mit / start with: python -m streamlit run plotter_stadtkarte.py

Deutsch und English in einer Datei. Die Sprache wird oben auf der Seite umgeschaltet;
Kartenausschnitt und Einstellungen bleiben dabei erhalten (Browser-Speicher).
"""

import streamlit as st
import streamlit.components.v1 as components

KARTE_DE = """
<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>
:root { color-scheme: light; --bg: #ffffff; --fg: #1c2420; --muted: #526055; --card: #ffffff;
  --line: #d0d4da; --line-strong: #aeb8b1; --field: #ffffff; --map-bg: #e8eee8; --accent: #1f78c1;
  --help: #3d5a80; }
:root[data-mode="dark"] { color-scheme: dark; --bg: #14181d; --fg: #e6e9ee; --muted: #a3adb8; --card: #1d232a;
  --line: #3a434d; --line-strong: #56616d; --field: #252c34; --map-bg: #1b2026; --accent: #5aa9e6;
  --help: #8fb4dd; }
html, body { height: 100%; }
body { margin: 0; font-family: system-ui, sans-serif; background: var(--bg); color: var(--fg); }
#workspace { display: grid; grid-template-columns: minmax(200px, 270px) minmax(0, 1fr);
  gap: 14px; align-items: stretch; height: 100vh; }
#canvas { position: relative; height: 100vh; overflow: hidden; }
#controls { height: 100vh; overflow-y: auto; box-sizing: border-box; scrollbar-gutter: stable; }
:root[data-mode="dark"] .leaflet-tile-pane { filter: invert(1) hue-rotate(180deg) brightness(.92) contrast(.9); }
@media (max-width: 550px) {
  #workspace { grid-template-columns: 1fr; height: auto; }
  #controls { height: auto; max-height: 80vh; }
  #canvas { height: 480px; }
}
.handle { position: absolute; z-index: 490; transform: translate(-50%, -50%);
  color: #382015; background: #fff3e9; border: 2px solid #ee7832;
  width: 29px; height: 29px; border-radius: 50%; touch-action: none; }
#drag-center { cursor: move; }
#drag-size { cursor: nwse-resize; }

#map { position: absolute; inset: 0; background: var(--map-bg); }
#controls { display: flex; flex-direction: column; gap: 7px; padding: 0 4px; }
#controls label { font-size: 13px; font-weight: 600; }
#controls h2 { font-size: 17px; margin: 5px 0 0; }
#controls small { color: var(--muted); }
#controls small.help { color: var(--help); font-size: 12px; line-height: 1.35; grid-column: 1 / -1; display: block; }
#controls.nohelp small.help { display: none; }
[hidden] { display: none !important; }
#theme-gallery { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 6px 0 10px; }
#theme-gallery button { display: grid; gap: 4px; padding: 4px; border: 2px solid var(--line); border-radius: 8px;
  background: var(--card); cursor: pointer; font: inherit; font-size: 12px; font-weight: 600; text-align: left; color: var(--fg); }
#theme-gallery button:hover { border-color: var(--line-strong); }
#theme-gallery button[aria-pressed="true"] { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }
#theme-gallery svg { width: 100%; height: auto; display: block; border-radius: 4px; background: #fff; border: 1px solid var(--line); }
#custom-size { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }
#custom-size[hidden] { display: none; }
#custom-size input { width: 100%; box-sizing: border-box; }
#plot-area { font-weight: 700; }
#drawing { display: grid; gap: 7px; }
#drawing label { display: flex; align-items: center; gap: 6px; }
#drawing input[type="number"] { width: 70px; }
#drawing p { margin: 0; font-size: 13px; }
#pen-colors { display: grid; grid-template-columns: 1fr; gap: 4px; }
#pen-colors .pen { display: grid; grid-template-columns: minmax(0, 1fr) 40px 62px; align-items: center; gap: 6px; }
#pen-colors .pen span { font-weight: 500; overflow-wrap: anywhere; }
#pen-colors .pen input[type="number"] { width: 100%; box-sizing: border-box; }
#pen-colors input[type="color"] { width: 36px; height: 26px; padding: 1px; }
#drawing fieldset.hatch { display: grid; grid-template-columns: 1fr 1fr; gap: 5px;
  margin: 0; padding: 4px 6px 6px; border: 1px solid var(--line); border-radius: 5px; }
#drawing fieldset.hatch legend { font-size: 13px; font-weight: 600; padding: 0 4px; }
#drawing fieldset.hatch label { display: grid; gap: 2px; font-weight: 500; }
#symbol-list details { margin: 2px 0; }
#symbol-list summary { font-size: 13px; font-weight: 600; cursor: pointer; }
#symbol-list label { font-weight: 500; }
#drawing fieldset.hatch input[type="number"] { width: 100%; box-sizing: border-box; }

#controls input, #controls select, #controls button {
  font: inherit; padding: 5px 7px; border: 1px solid var(--line-strong); border-radius: 5px;
  background: var(--field); color: var(--fg);
}
#controls button { cursor: pointer; }
#export-bar { position: sticky; bottom: 0; z-index: 5; display: grid; gap: 6px; margin-top: auto;
  padding: 8px 0 8px; background: var(--bg); border-top: 1px solid var(--line); }
#export-bar #export-svg { background: var(--accent); color: #fff; border-color: var(--accent); font-weight: 700; padding: 8px; }
#export-bar #export-svg:disabled { opacity: .6; cursor: progress; }
#export-bar #export-status { margin: 0; font-size: 12px; max-height: 6.5em; overflow-y: auto; }
#download-svg { display: block; text-align: center; padding: 8px; border-radius: 6px; font-weight: 700;
  text-decoration: none; background: #2e7d46; color: #fff; }
#download-svg:hover { background: #256b3b; }
#svg-source summary { font-size: 12px; cursor: pointer; }
#svg-text { width: 100%; box-sizing: border-box; }
#bounds { width: 100%; box-sizing: border-box; }
#notice { font-size: 13px; margin: 0; }
#frame { position: absolute; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 450; }
#status {
  position: absolute; left: 12px; bottom: 28px; z-index: 500;
  background: var(--card); color: var(--fg); padding: 7px 10px; border-radius: 6px;
  font-size: 13px; pointer-events: none;
}
</style>
</head>
<body>
<div id="workspace">
<aside id="controls" aria-label="Plot-Einstellungen">
  <h2>Ansicht</h2>
  <label for="ui-mode">Darstellung der Oberfläche</label>
  <select id="ui-mode"><option value="auto">Automatisch (wie System)</option>
    <option value="light">Hell</option><option value="dark">Dunkel</option></select>
  <label><input id="show-help" type="checkbox" checked> Erklärungen zu den Feldern anzeigen</label>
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
    <label><input id="draw-border" type="checkbox"> Umrandung zeichnen</label>
    <p id="drawing-area"></p>
    <label><input id="clean-roads" type="checkbox" checked> Straßennetz vereinfachen</label>
    <label for="clean-length">Stichstraßen kürzer als (mm)
      <input id="clean-length" type="number" min="0" step="any" value="3"></label>
    <label><input id="clean-service" type="checkbox"> Zufahrten und Parkplatzwege weglassen</label>
    <label><input id="clear-bridges" type="checkbox" checked> Wasserschraffur an Brücken aussparen</label>
    <small>Die Brückenoption hält die Wasserschraffur unter Brücken frei. Die Vereinfachung wirkt auf die Ebene „Straßen und Wege“.</small>
    <h2>SVG-Ebenen</h2>
    <label><input id="layer-roads" type="checkbox" checked> Straßen und Wege</label>
    <label><input id="layer-rail" type="checkbox" checked> Schienen und Tram</label>
    <label><input id="layer-buildings" type="checkbox"> Gebäude</label>
    <label><input id="layer-water" type="checkbox" checked> Wasser</label>
    <label><input id="layer-parks" type="checkbox"> Parks und Gärten</label>
    <label><input id="layer-meadows" type="checkbox"> Wiesen und Freiflächen</label>
    <label><input id="layer-forest" type="checkbox"> Wald</label>
    <label><input id="layer-landuse" type="checkbox"> Weitere Landnutzung (OSM)</label>
    <details id="landuse-types">
      <summary>Welche Landnutzung?</summary>
      <label><input id="lu-allotments" type="checkbox" checked> Kleingärten</label>
      <label><input id="lu-cemetery" type="checkbox" checked> Friedhöfe</label>
      <label><input id="lu-sports" type="checkbox" checked> Sport- und Spielplätze</label>
      <label><input id="lu-farmland" type="checkbox"> Acker, Obst, Weinbau</label>
      <label><input id="lu-industrial" type="checkbox"> Gewerbe und Industrie</label>
      <label><input id="lu-residential" type="checkbox"> Wohngebiete</label>
      <label><input id="lu-other" type="checkbox"> Brachen und Baustellen</label>
    </details>
    <label><input id="layer-symbols" type="checkbox" checked> Symbole (Kirchen, Bahnhöfe …)</label>
    <h2>Symbole</h2>
    <label for="symbol-size">Symbolgröße (mm)
      <input id="symbol-size" type="number" min="1" step="any" value="3.5"></label>
    <small>Symbole bleiben auf dem Papier aufrecht, auch bei gedrehter Karte. Gleiche Symbole nähern sich nicht näher als das 1,6-fache der Größe.</small>
    <div id="symbol-list"></div>
    <h2>Stiftfarben</h2>
    <div id="theme-gallery" role="group" aria-label="Themes"></div>
    <label for="theme">Theme</label>
    <select id="theme"></select>
    <div id="pen-colors"></div>
    <label><input id="road-classes" type="checkbox" checked> Straßen nach Klasse einfärben</label>
    <label for="dash-length">Fuß- und Radwege gestrichelt · Strichlänge (mm)
      <input id="dash-length" type="number" min="0.3" step="any" value="1.6"></label>
    <label for="dash-gap">Lücke (mm)
      <input id="dash-gap" type="number" min="0.3" step="any" value="1"></label>
    <small>Fuß- und Radwege werden immer als einzelne Striche geschrieben (echte Pfade, kein stroke-dasharray).</small>
    <label><input id="road-fill" type="checkbox" checked> Fahrbahnen als Streifen füllen (Parallelstriche)</label>
    <small>Breite der Fahrbahn auf dem Papier in mm (Mitte der äußeren Striche). 0 = nur Mittellinie. Die Zahl der Striche folgt aus der Strichstärke der Klasse (Abstand mindestens das 1,2-fache).</small>
    <label for="rw-autobahn">Autobahn, Schnellstraße (mm)
      <input id="rw-autobahn" type="number" min="0" step="any" value="2.4"></label>
    <label for="rw-haupt">Hauptstraße (mm)
      <input id="rw-haupt" type="number" min="0" step="any" value="1.8"></label>
    <label for="rw-land">Landesstraße (mm)
      <input id="rw-land" type="number" min="0" step="any" value="1.5"></label>
    <label for="rw-neben">Nebenstraße (mm)
      <input id="rw-neben" type="number" min="0" step="any" value="1.2"></label>
    <label for="rw-wohn">Wohnstraße, Zufahrt (mm)
      <input id="rw-wohn" type="number" min="0" step="any" value="0.9"></label>
    <label for="rail-gauge">Tram: Abstand der zwei Schienenlinien (mm)
      <input id="rail-gauge" type="number" min="0.3" step="any" value="1"></label>
    <label for="rail-tie">Bahn: Schwellenabstand (mm)
      <input id="rail-tie" type="number" min="0.5" step="any" value="2.2"></label>
    <label for="rail-tie-length">Bahn: Schwellenlänge (mm)
      <input id="rail-tie-length" type="number" min="0.4" step="any" value="1.6"></label>
    <small>Tram = zwei Parallellinien, Bahn = eine Linie mit Querstrichen. So sind beide von Straßen (gefüllte Streifen) klar zu unterscheiden.</small>
    <small>Je Stiftfarbe gibt es eine Strichstärke (mm). Sie wird als Linienbreite in die SVG geschrieben und geht in die Abstandsberechnung ein. Gleiche Farben sind ein Stift und nehmen die größte Angabe. Die Farbe steht als Linienfarbe in jeder Ebene, damit ein Plotterprogramm jeder Ebene einen Stift zuordnen kann.</small>
    <label><input id="hatch-gap" type="checkbox"> Schraffurabstand als freien Zwischenraum rechnen (Strichstärke wird addiert)</label>
    <h2>Schraffur je Fläche</h2>
    <small>Winkel: Richtung der Linien auf dem Papier, im Uhrzeigersinn von der Waagerechten (45° = bisherige Diagonale).</small>
    <fieldset class="hatch" id="hatch-buildings"><legend>Gebäude</legend>
      <label for="hatch-spacing-buildings">Abstand (mm)
        <input id="hatch-spacing-buildings" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-buildings">Winkel (°)
        <input id="hatch-angle-buildings" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-water"><legend>Wasser</legend>
      <label for="hatch-spacing-water">Abstand (mm)
        <input id="hatch-spacing-water" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-water">Winkel (°)
        <input id="hatch-angle-water" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-parks"><legend>Parks und Gärten</legend>
      <label for="hatch-spacing-parks">Abstand (mm)
        <input id="hatch-spacing-parks" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-parks">Winkel (°)
        <input id="hatch-angle-parks" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-meadows"><legend>Wiesen und Freiflächen</legend>
      <label for="hatch-spacing-meadows">Abstand (mm)
        <input id="hatch-spacing-meadows" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-meadows">Winkel (°)
        <input id="hatch-angle-meadows" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-forest"><legend>Wald</legend>
      <label for="forest-mode" style="grid-column: 1 / -1">Darstellung
        <select id="forest-mode"><option value="symbols">Baumsymbole</option>
          <option value="hatch">Schraffur</option><option value="both">Symbole und Schraffur</option></select></label>
      <label for="forest-sym-spacing">Symbolabstand (mm)
        <input id="forest-sym-spacing" type="number" min="1.5" step="any" value="7"></label>
      <label for="forest-sym-size">Symbolgröße (mm)
        <input id="forest-sym-size" type="number" min="0.8" step="any" value="2.4"></label>
      <label for="hatch-spacing-forest">Abstand (mm)
        <input id="hatch-spacing-forest" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-forest">Winkel (°)
        <input id="hatch-angle-forest" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-landuse"><legend>Weitere Landnutzung</legend>
      <label for="hatch-spacing-landuse">Abstand (mm)
        <input id="hatch-spacing-landuse" type="number" min="0.1" step="any" value="3"></label>
      <label for="hatch-angle-landuse">Winkel (°)
        <input id="hatch-angle-landuse" type="number" step="any" value="135"></label>
    </fieldset>
  </section>
  <details id="svg-source" hidden>
    <summary>SVG-Quelltext zum Kopieren</summary>
    <textarea id="svg-text" aria-label="SVG-Quelltext" rows="4" readonly></textarea>
  </details>
  <div id="export-bar">
    <button id="export-svg" type="button">SVG exportieren</button>
    <p id="export-status" role="status" aria-live="polite" style="overflow-wrap: anywhere; user-select: text"></p>
    <a id="download-svg" download="stadtkarte.svg" hidden>SVG herunterladen</a>
  </div>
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
  // clipRange returns the part of a-b inside a convex polygon (counter-clockwise
  // in the sense of the frame polygons) as parameters [enter, leave] along a-b.
  function clipRange(a, b, polygon) {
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
    return [enter, leave];
  }

  function clipSegment(a, b, polygon) {
    const range = clipRange(a, b, polygon);
    if (!range) return null;
    const [enter, leave] = range;
    return [[a[0] + enter * (b[0] - a[0]), a[1] + enter * (b[1] - a[1])],
      [a[0] + leave * (b[0] - a[0]), a[1] + leave * (b[1] - a[1])]];
  }

  // Remove the parts of a-b that lie inside any blocker polygon (bridge decks).
  function subtractBlockers(a, b, blockers) {
    const cuts = [];
    for (const polygon of blockers) {
      const range = clipRange(a, b, polygon);
      if (range) cuts.push(range);
    }
    if (!cuts.length) return {pieces: [[a, b]], cut: false};
    cuts.sort((x, y) => x[0] - y[0]);
    const at = t => [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])];
    const pieces = [];
    let from = 0;
    for (const [enter, leave] of cuts) {
      if (enter > from) pieces.push([at(from), at(enter)]);
      from = Math.max(from, leave);
    }
    if (from < 1) pieces.push([at(from), b]);
    return {pieces, cut: true};
  }

  function bridgeWidth(tags) {
    const given = Number.parseFloat(String(tags.width).replace(",", "."));
    if (given > 0 && given < 100) return given;
    const byType = {motorway: 12, trunk: 12, primary: 9, secondary: 8, tertiary: 7,
      residential: 7, unclassified: 7, living_street: 6, service: 4, track: 3,
      footway: 3, path: 3, cycleway: 3, pedestrian: 4, steps: 2,
      rail: 5, light_rail: 5, tram: 4, subway: 5, narrow_gauge: 4};
    return byType[tags.highway || tags.railway] ?? 6;
  }

  // One rectangle per bridge segment, as wide as the deck and extended by half
  // a deck width at both ends so bends leave no gaps. Same winding as the frame.
  function bridgeBlockers(bridges, project, mmPerMeter) {
    const blockers = [];
    for (const {tags, geometry} of bridges) {
      const points = geometry.map(point => project(point));
      if (points.some(point => !point)) continue;
      const half = Math.max(0.3, bridgeWidth(tags) / 2 * mmPerMeter);
      for (let i = 1; i < points.length; i++) {
        const [ax, ay] = points[i - 1];
        const [bx, by] = points[i];
        const length = Math.hypot(bx - ax, by - ay);
        if (length < 1e-9) continue;
        const ux = (bx - ax) / length;
        const uy = (by - ay) / length;
        const nx = -uy;
        const ny = ux;
        const p = [ax - ux * half, ay - uy * half];
        const q = [bx + ux * half, by + uy * half];
        const quad = [[p[0] + nx * half, p[1] + ny * half], [q[0] + nx * half, q[1] + ny * half],
          [q[0] - nx * half, q[1] - ny * half], [p[0] - nx * half, p[1] - ny * half]];
        const area = quad.reduce((sum, [x, y], k) => {
          const [x2, y2] = quad[(k + 1) % quad.length];
          return sum + x * y2 - x2 * y;
        }, 0);
        blockers.push(area < 0 ? quad.reverse() : quad);
      }
    }
    return blockers;
  }

  // Pen colours per layer. "Standard" is the palette used before themes existed.
  const themes = {
    // Pen colours derived from the hues of the standard OpenStreetMap map, darkened
    // so they read as lines on white paper: orange houses, green parks, blue water.
    osm: {label: "OSM Original", landuse: "#b8a06a", roads: "#6b625a", buildings: "#e0832e", water: "#4a9fd4",
      parks: "#3da35d", meadows: "#8fcf5a", forest: "#2e7d46", border: "#3a3a3a",
      "sym-verkehr": "#1f78c1", "sym-kultur": "#8a5a1c", "sym-freizeit": "#2f9a52",
      "sym-gesundheit": "#c23b3b"},
    standard: {label: "Klassisch", roads: "#222222", buildings: "#8c5749", water: "#256db0",
      parks: "#477840", meadows: "#6a9a3c", forest: "#2f5a2c", border: "#222222"},
    schwarz: {label: "Schwarz (ein Stift)", roads: "#111111", buildings: "#111111", water: "#111111",
      parks: "#111111", meadows: "#111111", forest: "#111111", border: "#111111"},
    blueprint: {label: "Blueprint", roads: "#0b2a5b", buildings: "#1f4f9c", water: "#3b82d6",
      parks: "#2a66b8", meadows: "#5b9be0", forest: "#143c78", border: "#0b2a5b"},
    terracotta: {label: "Terracotta", roads: "#3b2a22", buildings: "#b5532f", water: "#2f7f8f",
      parks: "#6f7f3a", meadows: "#a3a04a", forest: "#4d5a2a", border: "#3b2a22"},
    kueste: {label: "Küste", roads: "#2b3a42", buildings: "#7a8c96", water: "#0a8fc4",
      parks: "#3f9a7b", meadows: "#7fc4a8", forest: "#1f6f5c", border: "#2b3a42"},
    wueste: {label: "Wüste", roads: "#4a3a28", buildings: "#a8683a", water: "#2e8aa8",
      parks: "#8a8a3a", meadows: "#c4a35a", forest: "#5c6b2a", border: "#4a3a28"},
    alpin: {label: "Alpin", roads: "#30363d", buildings: "#7b5e4b", water: "#3a7fb8",
      parks: "#3f7a3a", meadows: "#7aa65a", forest: "#1f4a2a", border: "#30363d"},
    smaragd: {label: "Smaragd", roads: "#12332a", buildings: "#2f8f6a", water: "#1d6fa8",
      parks: "#1f9a5a", meadows: "#6fcf97", forest: "#0f5a3a", border: "#12332a"},
    mokka: {label: "Mokka", roads: "#2e1f16", buildings: "#7a4a2e", water: "#5a6f8a",
      parks: "#6a5a2e", meadows: "#a08a52", forest: "#4a3a1e", border: "#2e1f16"}
  };
  for (const theme of Object.values(themes)) {
    // Themes without their own symbol colours reuse their layer pens.
    theme["sym-verkehr"] ??= theme.water;
    theme["sym-kultur"] ??= theme.buildings;
    theme["sym-freizeit"] ??= theme.parks;
    theme["sym-gesundheit"] ??= theme.roads;
  }
  const roadClasses = [
    {id: "autobahn", label: "Autobahn, Schnellstraße", types: ["motorway", "motorway_link", "trunk", "trunk_link"]},
    {id: "haupt", label: "Hauptstraße", types: ["primary", "primary_link"]},
    {id: "land", label: "Landesstraße", types: ["secondary", "secondary_link"]},
    {id: "neben", label: "Nebenstraße", types: ["tertiary", "tertiary_link", "unclassified"]},
    {id: "wohn", label: "Wohnstraße, Zufahrt", types: ["residential", "living_street", "service", "road"]},
    {id: "fuss", label: "Fuß- und Gehwege", types: ["footway", "pedestrian", "steps", "path", "corridor"]},
    {id: "rad", label: "Radwege", types: ["cycleway"]},
    {id: "feld", label: "Feld- und Waldwege", types: ["track", "bridleway"]}
  ];
  // Unknown highway values count as residential streets.
  const roadClassOf = tags => (roadClasses.find(item => item.types.includes(tags?.highway)) ?? roadClasses[4]).id;
  Object.assign(themes.osm, {"rail-tram": "#8a3fa8", "rail-bahn": "#4d4d4d", "road-autobahn": "#d9576f", "road-haupt": "#e8963a", "road-land": "#c4a800",
    "road-neben": "#6b625a", "road-wohn": "#8f8780", "road-fuss": "#c0605a", "road-rad": "#2f6fd0",
    "road-feld": "#8a6a3a"});
  for (const theme of Object.values(themes)) {
    for (const item of roadClasses) theme["road-" + item.id] ??= theme.roads;
    theme.landuse ??= theme.meadows;
    theme["rail-tram"] ??= theme.roads;
    theme["rail-bahn"] ??= theme.roads;
  }
  const colorSlots = [
    ["roads", "Straßen (ohne Klassen)", 0.3], ["buildings", "Gebäude", 0.25], ["water", "Wasser", 0.25],
    ["parks", "Parks", 0.25], ["meadows", "Wiesen", 0.25], ["forest", "Wald", 0.25],
    ["landuse", "Weitere Landnutzung", 0.25],
    ["border", "Umrandung", 0.4],
    ["road-autobahn", "Straßen · Autobahn", 0.5], ["road-haupt", "Straßen · Hauptstraße", 0.4],
    ["road-land", "Straßen · Landesstraße", 0.35], ["road-neben", "Straßen · Nebenstraße", 0.3],
    ["road-wohn", "Straßen · Wohnstraße", 0.25], ["road-fuss", "Straßen · Fußwege", 0.2],
    ["road-rad", "Straßen · Radwege", 0.2], ["road-feld", "Straßen · Feldwege", 0.2],
    ["rail-tram", "Schienen · Tram", 0.25], ["rail-bahn", "Schienen · Bahn", 0.25],
    ["sym-verkehr", "Symbole Verkehr, Wasser", 0.25], ["sym-kultur", "Symbole Kultur", 0.25],
    ["sym-freizeit", "Symbole Freizeit", 0.25], ["sym-gesundheit", "Symbole Gesundheit, Bildung", 0.25]
  ];
  const colorIds = colorSlots.map(([id]) => id);

  // ---- Symbols: drawn from a few strokes, in a unit square (-1…1, y down) ----
  const circle = (cx, cy, r, n = 20) => Array.from({length: n + 1}, (_, i) =>
    [cx + r * Math.cos(2 * Math.PI * i / n), cy + r * Math.sin(2 * Math.PI * i / n)]);
  const rectangle = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]];
  const glyphs = {
    P: [[[-.4, .7], [-.4, -.7], [.15, -.7], [.4, -.45], [.4, -.2], [.15, .05], [-.4, .05]]],
    H: [[[-.4, -.7], [-.4, .7]], [[.4, -.7], [.4, .7]], [[-.4, 0], [.4, 0]]],
    T: [[[-.5, -.7], [.5, -.7]], [[0, -.7], [0, .7]]],
    B: [[[-.4, .7], [-.4, -.7], [.15, -.7], [.4, -.45], [.15, -.05], [-.4, -.05]],
      [[.15, -.05], [.45, .2], [.45, .45], [.15, .7], [-.4, .7]]],
    S: [[[.4, -.5], [.2, -.7], [-.25, -.7], [-.45, -.45], [-.25, -.15], [.25, .15], [.45, .4],
      [.25, .7], [-.2, .7], [-.4, .5]]],
    W: [[[-.6, -.7], [-.3, .7], [0, -.2], [.3, .7], [.6, -.7]]],
    C: [[[.45, -.45], [.25, -.7], [-.2, -.7], [-.45, -.4], [-.45, .4], [-.2, .7], [.25, .7], [.45, .45]]],
    i: [[[0, -.7], [0, -.55]], [[0, -.25], [0, .7]]]
  };
  const glyph = (letter, scale = 1, dx = 0, dy = 0) =>
    glyphs[letter].map(line => line.map(([x, y]) => [x * scale + dx, y * scale + dy]));
  const house = [[-.9, -.1], [0, -.7], [.9, -.1], [-.9, -.1]];
  const wave = y => Array.from({length: 13}, (_, i) =>
    [-.9 + 1.8 * i / 12, y + .22 * Math.sin(2 * Math.PI * i / 6)]);

  const symbolCategories = {
    verkehr: "Verkehr und Wasser", kultur: "Kultur und Öffentliches",
    freizeit: "Freizeit und Natur", gesundheit: "Gesundheit und Bildung"
  };
  // minArea: skip mapped areas smaller than the symbol (private pools, tiny car parks).
  const symbolCatalog = [
    {id: "bahnhof", label: "Bahnhof, Haltepunkt", cat: "verkehr",
      filters: [[["railway", "station"]], [["railway", "halt"]]],
      draw: () => [circle(0, 0, .9), [[-.9, 0], [.9, 0]]]},
    {id: "tram", label: "Straßenbahn-Haltestelle", cat: "verkehr",
      filters: [[["railway", "tram_stop"]]], draw: () => [circle(0, 0, .95), ...glyph("T", .8)]},
    {id: "busbahnhof", label: "Busbahnhof", cat: "verkehr",
      filters: [[["amenity", "bus_station"]]], draw: () => [circle(0, 0, .95), ...glyph("B", .8)]},
    {id: "parkplatz", label: "Parkplatz", cat: "verkehr", minArea: true,
      filters: [[["amenity", "parking"], ["parking", "!underground"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), ...glyph("P", .9)]},
    {id: "schleuse", label: "Schleuse", cat: "verkehr",
      filters: [[["waterway", "lock_gate"]]], draw: () => [[[-.5, -.9], [-.5, .9]], [[.5, -.9], [.5, .9]]]},
    {id: "wehr", label: "Wehr", cat: "verkehr",
      filters: [[["waterway", "weir"]]],
      draw: () => [[[-.9, 0], [.9, 0]], [[-.9, -.5], [-.45, .5], [0, -.5], [.45, .5], [.9, -.5]]]},
    {id: "schwimmbad", label: "Schwimmbad", cat: "verkehr", minArea: true,
      filters: [[["leisure", "swimming_pool"], ["access", "!private"]], [["leisure", "water_park"]],
        [["leisure", "sports_centre"], ["sport", "swimming"]]],
      draw: () => [wave(-.4), wave(.4)]},
    {id: "wasserturm", label: "Wasserturm", cat: "verkehr",
      filters: [[["man_made", "water_tower"]]],
      draw: () => [circle(0, -.45, .45), [[-.15, -.05], [-.15, .9]], [[.15, -.05], [.15, .9]]]},
    {id: "kirche", label: "Kirche", cat: "kultur",
      filters: [[["amenity", "place_of_worship"], ["religion", "christian"]]],
      draw: () => [[[0, -1], [0, 1]], [[-.6, -.4], [.6, -.4]]]},
    {id: "museum", label: "Museum", cat: "kultur", filters: [[["tourism", "museum"]]],
      draw: () => [[[-.9, -.2], [0, -.9], [.9, -.2], [-.9, -.2]], [[-.6, -.2], [-.6, .7]],
        [[-.2, -.2], [-.2, .7]], [[.2, -.2], [.2, .7]], [[.6, -.2], [.6, .7]], [[-.9, .7], [.9, .7]]]},
    {id: "theater", label: "Theater", cat: "kultur", filters: [[["amenity", "theatre"]]],
      draw: () => [circle(0, 0, .9), [[-.3, -.35], [-.3, -.15]], [[.3, -.35], [.3, -.15]],
        Array.from({length: 9}, (_, i) => {
          const a = (25 + 130 * i / 8) * Math.PI / 180;
          return [.5 * Math.cos(a), .05 + .45 * Math.sin(a)];
        })]},
    {id: "burg", label: "Burg, Schloss", cat: "kultur", filters: [[["historic", "castle"]]],
      draw: () => [[[-.6, .85], [-.6, -.85], [-.3, -.85], [-.3, -.5], [0, -.5], [0, -.85], [.3, -.85],
        [.3, -.5], [.6, -.5], [.6, .85], [-.6, .85]]]},
    {id: "aussichtsturm", label: "Aussichtsturm", cat: "kultur",
      filters: [[["man_made", "tower"], ["tower:type", "observation"]]],
      draw: () => [[[-.35, .9], [-.2, -.5], [.2, -.5], [.35, .9]],
        [[-.6, -.5], [.6, -.5], [.5, -.9], [-.5, -.9], [-.6, -.5]]]},
    {id: "touristinfo", label: "Touristeninformation", cat: "kultur",
      filters: [[["tourism", "information"], ["information", "office"]]],
      draw: () => [circle(0, 0, .95), ...glyph("i", .9)]},
    {id: "rathaus", label: "Rathaus", cat: "kultur", filters: [[["amenity", "townhall"]]],
      draw: () => [house, rectangle(-.8, -.1, .8, .85), [[0, -.7], [0, -1]]]},
    {id: "wc", label: "Öffentliche Toilette", cat: "kultur", filters: [[["amenity", "toilets"]]],
      draw: () => [...glyph("W", .5, -.5), ...glyph("C", .5, .5)]},
    {id: "aussichtspunkt", label: "Aussichtspunkt", cat: "freizeit",
      filters: [[["tourism", "viewpoint"]]],
      draw: () => [[[0, -.95], [.95, 0], [0, .95], [-.95, 0], [0, -.95]], circle(0, 0, .3, 12)]},
    {id: "spielplatz", label: "Spielplatz", cat: "freizeit", minArea: true,
      filters: [[["leisure", "playground"]]],
      draw: () => [[[-.8, .9], [0, -.9], [.8, .9]], [[-.3, -.1], [-.3, .5]], [[.3, -.1], [.3, .5]],
        [[-.4, .5], [.4, .5]]]},
    {id: "stadion", label: "Stadion", cat: "freizeit", filters: [[["leisure", "stadium"]]],
      draw: () => [Array.from({length: 25}, (_, i) => [.95 * Math.cos(Math.PI * i / 12), .62 * Math.sin(Math.PI * i / 12)]),
        Array.from({length: 25}, (_, i) => [.55 * Math.cos(Math.PI * i / 12), .3 * Math.sin(Math.PI * i / 12)])]},
    {id: "friedhof", label: "Friedhof", cat: "freizeit",
      filters: [[["landuse", "cemetery"]], [["amenity", "grave_yard"]]],
      draw: () => [[[0, -.9], [0, .9]], [[-.5, -.4], [.5, -.4]]]},
    {id: "schule", label: "Schule", cat: "gesundheit", filters: [[["amenity", "school"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), ...glyph("S", .85)]},
    {id: "universitaet", label: "Hochschule, Universität", cat: "gesundheit",
      filters: [[["amenity", "university"]], [["amenity", "college"]]],
      draw: () => [[[-.9, -.2], [0, -.7], [.9, -.2], [0, .3], [-.9, -.2]],
        [[-.5, .05], [-.5, .6], [0, .9], [.5, .6], [.5, .05]]]},
    {id: "krankenhaus", label: "Krankenhaus", cat: "gesundheit", filters: [[["amenity", "hospital"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), [[0, -.55], [0, .55]], [[-.55, 0], [.55, 0]]]}
  ];

  // Forest symbols by leaf type: circle (broadleaved), triangle (needleleaved), circle with stem (mixed or unknown).
  const treeShapes = {
    broadleaved: () => [circle(0, 0, 1, 12)],
    needleleaved: () => [[[0, -1], [.85, .8], [-.85, .8], [0, -1]]],
    mixed: () => [circle(0, -.2, .8, 12), [[0, .6], [0, 1]]]
  };

  const layerStyles = {
    roads: {label: "Straßen und Wege", color: "#222222"},
    rail: {label: "Schienen und Tram", color: "#444444"},
    buildings: {label: "Gebäude", color: "#8c5749"},
    water: {label: "Wasser", color: "#256db0"},
    parks: {label: "Parks und Gärten", color: "#477840"},
    meadows: {label: "Wiesen und Freiflächen", color: "#6a9a3c"},
    forest: {label: "Wald", color: "#2f5a2c"},
    landuse: {label: "Weitere Landnutzung", color: "#8a7440"}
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

  function hatchPaths(rings, polygon, onPaper, spacing, angleDegrees = 45, blockers = [], stats = {}) {
    // Intersect parallel scan lines with all rings using the even-odd rule,
    // so inner rings (courtyards, islands) stay empty. The angle is the line
    // direction on paper, clockwise from horizontal (y points down); 45° is
    // the former fixed diagonal.
    const a = angleDegrees * Math.PI / 180;
    const c = Math.cos(a);
    const s = Math.sin(a);
    const rotate = ([x, y]) => [x * c + y * s, -x * s + y * c];
    const restore = (u, v) => [u * c - v * s, u * s + v * c];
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
          const [p, pv] = ring[i - 1];
          const [q, qv] = ring[i];
          if ((pv > v) !== (qv > v)) crossings.push(p + (q - p) * (v - pv) / (qv - pv));
        }
      }
      crossings.sort((x, y) => x - y);
      for (let i = 0; i + 1 < crossings.length; i += 2) {
        const start = restore(crossings[i], v);
        const end = restore(crossings[i + 1], v);
        const segment = clipSegment(start, end, polygon);
        if (!segment) continue;
        const {pieces, cut} = subtractBlockers(segment[0], segment[1], blockers);
        if (cut) stats.cut = (stats.cut || 0) + 1;
        for (const piece of pieces) {
          const [from, to] = piece.map(onPaper);
          if (from !== to) paths.push("M" + from + "L" + to);
        }
      }
    }
    return paths;
  }

  // Cut a polyline into dash pieces (centre line lengths), continuing around corners.
  function dashPolyline(points, dash, gap) {
    const pieces = [];
    let current = null;
    let drawing = true;
    let left = dash;
    for (let i = 1; i < points.length; i++) {
      const [ax, ay] = points[i - 1];
      const [bx, by] = points[i];
      const length = Math.hypot(bx - ax, by - ay);
      if (length === 0) continue;
      const ux = (bx - ax) / length;
      const uy = (by - ay) / length;
      if (drawing && !current) current = [[ax, ay]];
      let position = 0;
      while (position < length) {
        const step = Math.min(left, length - position);
        position += step;
        left -= step;
        const point = [ax + ux * position, ay + uy * position];
        if (drawing) current.push(point);
        if (left <= 1e-9) {
          if (drawing) {
            pieces.push(current);
            current = null;
            drawing = false;
            left = gap;
          } else {
            drawing = true;
            current = [point];
            left = dash;
          }
        }
      }
    }
    if (current && current.length > 1) pieces.push(current);
    return pieces;
  }

  const dashedRoadClasses = ["fuss", "rad"];

  // Parallel line at distance d (paper mm) to the left of the walking direction; mitred bends.
  function offsetPolyline(points, d) {
    const pts = points.filter((p, i) => i === 0 || Math.hypot(p[0] - points[i - 1][0], p[1] - points[i - 1][1]) > 1e-6);
    if (pts.length < 2) return pts;
    const normals = [];
    for (let i = 1; i < pts.length; i++) {
      const dx = pts[i][0] - pts[i - 1][0];
      const dy = pts[i][1] - pts[i - 1][1];
      const length = Math.hypot(dx, dy);
      normals.push([-dy / length, dx / length]);
    }
    return pts.map((p, i) => {
      const a = i > 0 ? normals[i - 1] : null;
      const b = i < normals.length ? normals[i] : null;
      if (!a || !b) {
        const n = a || b;
        return [p[0] + n[0] * d, p[1] + n[1] * d];
      }
      let mx = a[0] + b[0];
      let my = a[1] + b[1];
      const ml = Math.hypot(mx, my);
      if (ml < 1e-6) return [p[0] + a[0] * d, p[1] + a[1] * d];
      mx /= ml;
      my /= ml;
      const scale = 1 / Math.max(mx * a[0] + my * a[1], 0.5);
      return [p[0] + mx * d * scale, p[1] + my * d * scale];
    });
  }

  // A road as a strip: k parallel lines, at least 1.2 pen widths apart, spread over the width.
  function stripLines(points, width, pen) {
    const k = Math.floor(width / (1.2 * pen) + 1e-9) + 1;
    if (k < 2) return [points];
    return Array.from({length: k}, (_, i) => offsetPolyline(points, -width / 2 + i * width / (k - 1)));
  }

  // Short cross lines at an even distance along a line (railway sleepers).
  function crossTies(points, spacing, half) {
    const ties = [];
    let next = spacing / 2;
    let travelled = 0;
    for (let i = 1; i < points.length; i++) {
      const [ax, ay] = points[i - 1];
      const [bx, by] = points[i];
      const length = Math.hypot(bx - ax, by - ay);
      if (length === 0) continue;
      const ux = (bx - ax) / length;
      const uy = (by - ay) / length;
      while (next <= travelled + length) {
        const t = next - travelled;
        const x = ax + ux * t;
        const y = ay + uy * t;
        ties.push([[x + uy * half, y - ux * half], [x - uy * half, y + ux * half]]);
        next += spacing;
      }
      travelled += length;
    }
    return ties;
  }

  function pointInPolygon([x, y], polygon) {
    let inside = false;
    for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
      const [xi, yi] = polygon[i];
      const [xj, yj] = polygon[j];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inside = !inside;
    }
    return inside;
  }

  // Keep a symbol only when all four corners of its box lie inside the frame.
  function symbolFits([x, y], half, polygon) {
    return [[-1, -1], [1, -1], [1, 1], [-1, 1]].every(([dx, dy]) =>
      pointInPolygon([x + dx * half, y + dy * half], polygon));
  }

  function ringCentroid(points) {
    let area = 0;
    let cx = 0;
    let cy = 0;
    for (let i = 0; i < points.length - 1; i++) {
      const [x0, y0] = points[i];
      const [x1, y1] = points[i + 1];
      const cross = x0 * y1 - x1 * y0;
      area += cross;
      cx += (x0 + x1) * cross;
      cy += (y0 + y1) * cross;
    }
    if (Math.abs(area) < 1e-9) return null;
    return [cx / (3 * area), cy / (3 * area)];
  }

  function lineMidpoint(points) {
    let total = 0;
    for (let i = 1; i < points.length; i++) total += Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
    let walk = total / 2;
    for (let i = 1; i < points.length; i++) {
      const length = Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
      if (walk <= length && length > 0) {
        const t = walk / length;
        return [points[i - 1][0] + t * (points[i][0] - points[i - 1][0]),
          points[i - 1][1] + t * (points[i][1] - points[i - 1][1])];
      }
      walk -= length;
    }
    return points[0];
  }

  // Place point symbols for nodes and for the centres of mapped areas and lines.
  function symbolPaths(pois, enabled, size, geometry) {
    const {polygon, onPaper, project, widths = {}} = geometry;
    const half = size / 2;
    const placed = Object.fromEntries(enabled.map(id => [id, []]));
    const result = {};
    let count = 0;
    const candidates = [];
    for (const node of pois.nodes) candidates.push({tags: node.tags, at: project([node.lat, node.lon]), area: 0});
    for (const way of pois.ways) {
      const points = way.geometry.map(point => project(point));
      if (points.length < 2 || points.some(point => !point)) continue;
      const xs = points.map(point => point[0]);
      const ys = points.map(point => point[1]);
      const closed = points.length >= 4 && samePoint(way.geometry[0], way.geometry.at(-1));
      const at = closed ? ringCentroid(points) ?? lineMidpoint(points) : lineMidpoint(points);
      candidates.push({tags: way.tags, at,
        area: closed ? Math.min(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)) : 0});
    }
    for (const {tags, at, area} of candidates) {
      if (!tags || !at) continue;
      const symbol = symbolCatalog.find(item => enabled.includes(item.id) && matchFilters(tags, item.filters));
      if (!symbol) continue;
      if (symbol.minArea && area && area < size * 0.8) continue;
      if (!symbolFits(at, half + (widths["sym-" + symbol.cat] ?? 0) / 2, polygon)) continue;
      // The same place is often mapped as a point and as an area.
      if (placed[symbol.id].some(other => Math.hypot(other[0] - at[0], other[1] - at[1]) < size * 1.6)) continue;
      placed[symbol.id].push(at);
      const paths = symbol.draw().map(line =>
        "M" + line.map(([x, y]) => onPaper([at[0] + x * half, at[1] + y * half])).join("L"));
      (result[symbol.cat] ??= []).push(...paths);
      count += paths.length;
    }
    return {byCategory: result, count};
  }

  // Staggered grid of tree symbols inside an area; holes and the area's edge stay clear.
  function forestSymbolPaths(rings, polygon, onPaper, tags, spacing, size, width = 0) {
    const kind = tags?.leaf_type === "broadleaved" || tags?.leaf_type === "needleleaved"
      ? tags.leaf_type : "mixed";
    const half = size / 2;
    const shape = treeShapes[kind]();
    const all = rings.flat();
    const frame = polygon;
    const minX = Math.max(Math.min(...all.map(p => p[0])), Math.min(...frame.map(p => p[0])));
    const maxX = Math.min(Math.max(...all.map(p => p[0])), Math.max(...frame.map(p => p[0])));
    const minY = Math.max(Math.min(...all.map(p => p[1])), Math.min(...frame.map(p => p[1])));
    const maxY = Math.min(Math.max(...all.map(p => p[1])), Math.max(...frame.map(p => p[1])));
    const rowHeight = spacing * 0.866;
    const paths = [];
    const clearance = half * 1.15 + width / 2;
    for (let row = Math.ceil(minY / rowHeight); row * rowHeight <= maxY; row++) {
      const y = row * rowHeight;
      const shift = Math.abs(row % 2) * spacing / 2;
      for (let column = Math.ceil((minX - shift) / spacing); column * spacing + shift <= maxX; column++) {
        const point = [column * spacing + shift, y];
        let inside = false;
        for (const ring of rings) if (pointInPolygon(point, ring)) inside = !inside;
        if (!inside || !symbolFits(point, half + width / 2, frame)) continue;
        let near = false;
        for (const ring of rings) {
          for (let i = 1; i < ring.length && !near; i++) {
            const [ax, ay] = ring[i - 1];
            const [bx, by] = ring[i];
            const dx = bx - ax;
            const dy = by - ay;
            const length = dx * dx + dy * dy;
            const t = length ? Math.max(0, Math.min(1, ((point[0] - ax) * dx + (point[1] - ay) * dy) / length)) : 0;
            near = Math.hypot(point[0] - ax - t * dx, point[1] - ay - t * dy) < clearance;
          }
          if (near) break;
        }
        if (near) continue;
        for (const line of shape) {
          paths.push("M" + line.map(([x, z]) => onPaper([point[0] + x * half, point[1] + z * half])).join("L"));
        }
      }
    }
    return paths;
  }

  function layersToSvg(layers, geometry) {
    const {paperWidth, paperHeight, polygon, onPaper, project, drawBorder, hatch,
      bridgeBlockers: blockers = [], colors = {}, forest = {mode: "hatch"},
      symbols = {byCategory: {}, count: 0}, widths = {}, roadClassesOn = false, dash = {length: 1.6, gap: 1},
      roadStrip = {}, rail = {gauge: 1, tie: 2.2, tieLength: 1.6},
      simplify = {on: false, minLength: 3, dropService: false}} = geometry;
    const stats = {cut: 0, dashLines: 0, dashPieces: 0, stripLines: 0, railLines: 0, simplified: 0};
    let count = 0;
    const groups = [];
    const group = (id, label, color, paths, width = 0.2) =>
      '<g id="' + id + '" inkscape:groupmode="layer" inkscape:label="' + label + '">' +
      paths.map(d => '<path d="' + d + '" fill="none" stroke="' + color +
        '" stroke-width="' + width + '"/>').join("") + '</g>';

    for (const [id, {lines, areas}] of Object.entries(layers)) {
      const {label} = layerStyles[id];
      const color = colors[id] || layerStyles[id].color;
      if (id === "rail") {
        // Tram: two parallel lines. Railway: one line with sleepers.
        const byKind = {tram: [], bahn: []};
        for (const line of lines) {
          const points = line.map(project);
          if (!points.every(Boolean) || points.length < 2) continue;
          stats.railLines++;
          if (line.tags?.railway === "tram") {
            for (const side of [-1, 1]) byKind.tram.push(lineToPath(offsetPolyline(points, side * rail.gauge / 2), polygon, onPaper));
          } else {
            byKind.bahn.push(lineToPath(points, polygon, onPaper));
            for (const tie of crossTies(points, rail.tie, rail.tieLength / 2)) byKind.bahn.push(lineToPath(tie, polygon, onPaper));
          }
        }
        for (const [kind, text] of [["tram", "Tram"], ["bahn", "Bahn"]]) {
          const kindPaths = byKind[kind].filter(Boolean);
          if (!kindPaths.length) continue;
          count += kindPaths.length;
          groups.push(group("rail-" + kind, "Schienen · " + text,
            colors["rail-" + kind] || color, kindPaths, widths["rail-" + kind]));
        }
        continue;
      }
      // Simplify: drop service roads (optional) and short dead ends / loose pieces. A piece is a
      // dead end when one of its end points is used by no other road piece.
      let roadLines = lines;
      if (id === "roads" && simplify.on) {
        const keyOf = point => point[0].toFixed(7) + "," + point[1].toFixed(7);
        const uses = new Map();
        for (const line of lines) for (const key of new Set(line.map(keyOf))) uses.set(key, (uses.get(key) || 0) + 1);
        roadLines = lines.filter(line => {
          if (simplify.dropService && line.tags?.highway === "service") { stats.simplified++; return false; }
          if (line.length < 2 || !(simplify.minLength > 0)) return true;
          const pts = line.map(project);
          if (!pts.every(Boolean)) return true;
          let length = 0;
          for (let i = 1; i < pts.length; i++) length += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
          if (length >= simplify.minLength) return true;
          const openEnd = uses.get(keyOf(line[0])) === 1 || uses.get(keyOf(line.at(-1))) === 1;
          if (openEnd) { stats.simplified++; return false; }
          return true;
        });
      }
      const drawn = roadLines.flatMap(line => {
        const points = line.map(project);
        if (id === "roads") {
          const cls = roadClassOf(line.tags);
          if (dashedRoadClasses.includes(cls) && points.every(Boolean)) {
            const pieces = dashPolyline(points, dash.length, dash.gap);
            stats.dashLines++;
            stats.dashPieces += pieces.length;
            return pieces.map(piece => ({d: lineToPath(piece, polygon, onPaper), tags: line.tags}));
          }
          const stripWidth = roadStrip[cls] || 0;
          if (stripWidth > 0 && points.every(Boolean)) {
            const pen = widths[roadClassesOn ? "road-" + cls : "roads"] || 0.3;
            const parts = stripLines(points, stripWidth, pen);
            if (parts.length > 1) stats.stripLines++;
            return parts.map(part => ({d: lineToPath(part, polygon, onPaper), tags: line.tags}));
          }
        }
        return [{d: lineToPath(points, polygon, onPaper), tags: line.tags}];
      }).filter(item => item.d);
      const paths = drawn.map(item => item.d);
      for (const area of areas) {
        const rings = area.map(ring => ring.map(project));
        if (rings.some(ring => ring.some(point => !point))) continue;
        for (const ring of rings) {
          const outline = lineToPath(ring, polygon, onPaper);
          if (outline) paths.push(outline);
        }
        if (id === "forest" && forest.mode !== "hatch") {
          paths.push(...forestSymbolPaths(rings, polygon, onPaper, area.tags, forest.spacing, forest.size, widths.forest));
        }
        // Only area layers carry hatching; roads and centre lines stay lines.
        const setting = id === "forest" && forest.mode === "symbols" ? undefined : hatch[id];
        // Bridge decks interrupt the water hatching only.
        if (setting) paths.push(...hatchPaths(rings, polygon, onPaper, setting.spacing,
          setting.angle, id === "water" ? blockers : [], stats));
      }
      if (id === "roads" && roadClassesOn) {
        // One pen per road class, each with its own colour and line width.
        for (const item of roadClasses) {
          const classPaths = drawn.filter(line => roadClassOf(line.tags) === item.id).map(line => line.d);
          if (!classPaths.length) continue;
          count += classPaths.length;
          groups.push(group("roads-" + item.id, "Straßen · " + item.label,
            colors["road-" + item.id] || color, classPaths, widths["road-" + item.id]));
        }
        continue;
      }
      count += paths.length;
      groups.push(group(id, label, color, paths, widths[id]));
    }
    for (const [cat, paths] of Object.entries(symbols.byCategory)) {
      groups.push(group("symbols-" + cat, "Symbole · " + symbolCategories[cat],
        colors["sym-" + cat] || "#222222", paths, widths["sym-" + cat]));
    }
    count += symbols.count;
    if (!count) return null;
    if (drawBorder) {
      groups.push(group("border", "Umrandung", colors.border || "#222222",
        ["M" + polygon.map(onPaper).join("L") + "Z"], widths.border));
    }
    const svg = '<svg xmlns="http://www.w3.org/2000/svg"' +
      ' xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"' +
      ' width="' + paperWidth + 'mm" height="' + paperHeight + 'mm" viewBox="0 0 ' +
      paperWidth + ' ' + paperHeight + '">' +
      '<!-- © OpenStreetMap contributors · https://www.openstreetmap.org/copyright -->' +
      groups.join("") + '</svg>';
    return {svg, count, bridgeCuts: stats.cut, symbolCount: symbols.count, stats};
  }

  const landuseTypes = {
    allotments: [[["landuse", "allotments"]]],
    cemetery: [[["landuse", "cemetery"]], [["amenity", "grave_yard"]]],
    sports: [[["leisure", "pitch"]], [["leisure", "sports_centre"]], [["leisure", "playground"]]],
    farmland: [[["landuse", "farmland"]], [["landuse", "orchard"]], [["landuse", "vineyard"]], [["landuse", "farmyard"]]],
    industrial: [[["landuse", "industrial"]], [["landuse", "commercial"]], [["landuse", "retail"]]],
    residential: [[["landuse", "residential"]]],
    other: [[["landuse", "brownfield"]], [["landuse", "construction"]], [["landuse", "quarry"]]]
  };
  const layerFilters = {
    roads: [[["highway"], ["area", "!yes"]]],
    rail: [[["railway", "tram"], ["tunnel", "!yes"]], [["railway", "rail"], ["tunnel", "!yes"]],
      [["railway", "light_rail"], ["tunnel", "!yes"]], [["railway", "narrow_gauge"], ["tunnel", "!yes"]]],
    buildings: [[["building", "!no"]]],
    water: [[["natural", "water"]], [["waterway"]], [["landuse", "reservoir"]]],
    parks: [[["leisure", "park"]], [["leisure", "garden"]]],
    meadows: [
      [["landuse", "grass"]], [["landuse", "meadow"]], [["landuse", "village_green"]],
      [["landuse", "recreation_ground"]], [["natural", "grassland"]]
    ],
    forest: [[["natural", "wood"]], [["landuse", "forest"]]],
    // Additional land use: only the kinds ticked in the list are queried and drawn.
    get landuse() {
      return Object.entries(landuseTypes).filter(([id]) => control("lu-" + id).checked).flatMap(([, f]) => f);
    }
  };

  // A way tagged for several green layers is drawn once, in this priority order.
  const greenLayers = ["parks", "meadows", "forest", "landuse"];
  const areaLayers = ["buildings", "water", ...greenLayers];
  function greenOwner(tags) {
    return greenLayers.find(id => tagsMatch(tags, id));
  }

  function tagsMatch(tags, id) {
    return matchFilters(tags, layerFilters[id]);
  }

  function matchFilters(tags, filters) {
    return filters.some(filter => filter.every(([key, value]) => {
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
      const matching = selectedLayers.filter(id => id !== "roads" && id !== "rail" && tagsMatch(tags, id) &&
        (!greenLayers.includes(id) || greenOwner(tags) === id));
      if (!matching.length || members.some(member => !member.geometry ||
          member.geometry.length < 2 || member.geometry.some(point => !point))) continue;
      const outer = joinRings(members.filter(member => member.role !== "inner").map(m => m.geometry));
      const inner = joinRings(members.filter(member => member.role === "inner").map(m => m.geometry));
      if (!outer?.length || !inner) continue;
      for (const id of matching) {
        const rings = [...outer, ...inner];
        rings.tags = tags;
        layers[id].areas.push(rings);
        for (const member of members) assembledMembers[id].add(member.ref);
      }
    }
    for (const {id: wayId, tags, geometry} of ways) {
      if (!tags || !Array.isArray(geometry) || geometry.length < 2) continue;
      const closed = geometry.length >= 4 && geometry.every(Boolean) &&
        samePoint(geometry[0], geometry.at(-1));
      for (const id of selectedLayers) {
        if (assembledMembers[id].has(wayId) || !tagsMatch(tags, id)) continue;
        if (greenLayers.includes(id) && greenOwner(tags) !== id) continue;
        const area = closed && tags.area !== "no" &&
          (id === "buildings" || greenLayers.includes(id) ||
            (id === "water" && (tags.natural === "water" || tags.landuse === "reservoir" ||
              tags.waterway === "riverbank" || tags.area === "yes")));
        if (area) {
          const rings = [geometry];
          rings.tags = tags;
          layers[id].areas.push(rings);
        }
        else layers[id].lines.push(Object.assign(geometry.slice(), {tags}));
      }
    }
    return layers;
  }

  function bridgeWays(ways) {
    return ways.filter(way => way.tags?.bridge && way.tags.bridge !== "no" &&
      (way.tags.highway || way.tags.railway) && Array.isArray(way.geometry) &&
      way.geometry.length >= 2);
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
      const pointTags = Array.from(osm.querySelectorAll("node[id][lat][lon]"), node => ({
        tags: readTags(node), lat: Number(node.getAttribute("lat")), lon: Number(node.getAttribute("lon"))
      })).filter(node => Object.keys(node.tags).length);
      return {layers: selectLayers(ways, relations, selectedLayers), bridges: bridgeWays(ways),
        pois: {nodes: pointTags, ways: ways.filter(way => way.tags && way.geometry.length >= 2)}};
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
    const pointTags = data.elements.filter(item => item?.type === "node" && item.tags &&
      Number.isFinite(item.lat) && Number.isFinite(item.lon))
      .map(item => ({tags: item.tags, lat: item.lat, lon: item.lon}));
    return {layers: selectLayers(ways, relations, selectedLayers), bridges: bridgeWays(ways),
      pois: {nodes: pointTags, ways: ways.filter(way => way.tags && way.geometry.length >= 2)}};
  }

  function overpassQuery(bounds, selectedLayers, withBridges, symbolIds = []) {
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
        (id === "roads" || id === "rail" ? "" : 'relation["type"="multipolygon"]' + tags + bbox);
    }));
    if (withBridges) {
      // Bridge decks are needed even when the road layer itself is off.
      const bbox = "(" + bounds.join(",") + ");";
      for (const kind of ["highway", "railway"]) {
        selectors.push("way[" + '"' + kind + '"]["bridge"]["bridge"!="no"]' + bbox);
      }
    }
    const bbox = "(" + bounds.join(",") + ");";
    for (const symbol of symbolCatalog.filter(item => symbolIds.includes(item.id))) {
      for (const filter of symbol.filters) {
        const tags = filter.map(([key, value]) => value.startsWith("!")
          ? '["' + key + '"!="' + value.slice(1) + '"]' : '["' + key + '"="' + value + '"]').join("");
        selectors.push("node" + tags + bbox + "way" + tags + bbox);
      }
    }
    return "[out:json][timeout:90];(" + selectors.join("") + ");out geom;";
  }

  function osmMapUrl([south, west, north, east]) {
    // Limit these queries to small excerpts on the main OSM API.
    if ((north - south) * (east - west) > 0.02) return null;
    return "https://api.openstreetmap.org/api/0.6/map?" +
      new URLSearchParams({bbox: [west, south, east, north].join(",")});
  }

  async function loadLayers(query, directUrl, selectedLayers, report) {
    // The query is sent in the request body: with many symbol filters it is too long for a URL.
    const body = new URLSearchParams({data: query}).toString();
    const post = {method: "POST", body, headers: {"Content-Type": "application/x-www-form-urlencoded"}};
    const servers = [
      ["Overpass", "https://overpass-api.de/api/interpreter", post, 100000],
      ["Private.coffee", "https://overpass.private.coffee/api/interpreter", post, 100000]
    ];
    if (directUrl) servers.unshift(["OpenStreetMap", directUrl, {}, 20000]);
    const errors = [];
    for (const [name, url, options, limit] of servers) {
      report("Lade Kartenebenen · " + name + " (bis zu " + Math.round(limit / 1000) + " s) …");
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), limit);
      try {
        const response = await fetch(url, {...options, signal: controller.signal});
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
    const symbolSize = control("symbol-size").valueAsNumber;
    const enabledSymbols = control("layer-symbols").checked
      ? symbolCatalog.filter(item => control("sym-" + item.id).checked).map(item => item.id) : [];
    if (!selectedLayers.length && !enabledSymbols.length) {
      message.textContent = "Wähle mindestens eine SVG-Ebene oder ein Symbol.";
      return;
    }
    if (enabledSymbols.length && !(symbolSize >= 1)) {
      message.textContent = "Gib eine Symbolgröße ab 1 mm ein.";
      return;
    }
    // One line width per pen colour: equal colours are the same pen and take the largest value.
    const rawPens = colorIds.map(id => ({id, color: control("color-" + id).value.toLowerCase(),
      width: control("width-" + id).valueAsNumber}));
    if (rawPens.some(pen => !(pen.width >= 0.05))) {
      message.textContent = "Gib für jede Stiftfarbe eine Strichstärke ab 0,05 mm ein.";
      return;
    }
    const widestByColor = {};
    for (const pen of rawPens) widestByColor[pen.color] = Math.max(widestByColor[pen.color] ?? 0, pen.width);
    const widths = Object.fromEntries(rawPens.map(pen => [pen.id, widestByColor[pen.color]]));
    const dash = {length: control("dash-length").valueAsNumber, gap: control("dash-gap").valueAsNumber};
    if (selectedLayers.includes("roads")) {
      const penWidth = Math.max(widths["road-fuss"], widths["road-rad"]);
      if (!(dash.length >= 0.3 && dash.gap >= 0.3)) {
        message.textContent = "Strichlänge und Lücke der Fuß- und Radwege ab 0,3 mm eingeben.";
        return;
      }
      if (dash.length < penWidth || dash.gap < penWidth * 1.2) {
        message.textContent = "Fuß- und Radwege: Strichlänge mindestens " + decimals.format(penWidth) +
          " mm und Lücke mindestens " + decimals.format(penWidth * 1.2) + " mm (Strichstärke " +
          decimals.format(penWidth) + " mm).";
        return;
      }
    }
    const simplify = {on: control("clean-roads").checked, minLength: control("clean-length").valueAsNumber,
      dropService: control("clean-service").checked};
    if (selectedLayers.includes("roads") && simplify.on && !(simplify.minLength >= 0)) {
      message.textContent = "Gib für die Mindestlänge der Stichstraßen einen Wert ab 0 mm ein.";
      return;
    }
    if (selectedLayers.includes("landuse") && !Object.keys(landuseTypes).some(id => control("lu-" + id).checked)) {
      message.textContent = "Wähle für „Weitere Landnutzung“ mindestens eine Art aus.";
      return;
    }
    const roadStrip = {};
    if (control("road-fill").checked) {
      for (const id of ["autobahn", "haupt", "land", "neben", "wohn"]) {
        const value = control("rw-" + id).valueAsNumber;
        if (!(value >= 0)) {
          message.textContent = "Gib für die Fahrbahnbreite einen Wert ab 0 mm ein.";
          return;
        }
        roadStrip[id] = value;
      }
    }
    const rail = {gauge: control("rail-gauge").valueAsNumber, tie: control("rail-tie").valueAsNumber,
      tieLength: control("rail-tie-length").valueAsNumber};
    if (selectedLayers.includes("rail")) {
      const railWidth = Math.max(widths["rail-tram"], widths["rail-bahn"]);
      if (!(rail.gauge >= 0.3 && rail.tie >= 0.5 && rail.tieLength >= 0.4)) {
        message.textContent = "Tram-Abstand ab 0,3 mm, Schwellenabstand ab 0,5 mm und Schwellenlänge ab 0,4 mm eingeben.";
        return;
      }
      if (rail.gauge < railWidth * 1.2 || rail.tie < railWidth * 2.4) {
        message.textContent = "Schienen: Tram-Abstand mindestens " + decimals.format(railWidth * 1.2) +
          " mm und Schwellenabstand mindestens " + decimals.format(railWidth * 2.4) + " mm (Strichstärke " +
          decimals.format(railWidth) + " mm).";
        return;
      }
    }
    const forest = {mode: control("forest-mode").value,
      spacing: control("forest-sym-spacing").valueAsNumber, size: control("forest-sym-size").valueAsNumber};
    if (selectedLayers.includes("forest") && forest.mode !== "hatch") {
      if (!(forest.spacing >= 1.5 && forest.size >= 0.8)) {
        message.textContent = "Wald: Symbolabstand ab 1,5 mm und Symbolgröße ab 0,8 mm eingeben.";
        return;
      }
      if (forest.spacing < forest.size + widths.forest) {
        message.textContent = "Wald: Der Symbolabstand muss mindestens Symbolgröße plus Strichstärke betragen (" +
          decimals.format(forest.size + widths.forest) + " mm), sonst berühren sich die Bäume.";
        return;
      }
    }
    const box = selection.bbox;
    const bounds = [box.getSouth(), box.getWest(), box.getNorth(), box.getEast()];
    if (bounds[1] < -180 || bounds[3] > 180) {
      message.textContent = "Der Export unterstützt derzeit Ausschnitte zwischen −180° und 180° Länge.";
      return;
    }
    // Each area layer has its own spacing and angle; only selected ones are checked.
    const hatch = {};
    for (const id of selectedLayers.filter(id => id !== "roads" && id !== "rail" &&
        !(id === "forest" && forest.mode === "symbols"))) {
      const spacingField = control("hatch-spacing-" + id);
      const angleField = control("hatch-angle-" + id);
      const spacing = spacingField.valueAsNumber;
      const angle = angleField.valueAsNumber;
      if (!Number.isFinite(spacing) || !spacingField.checkValidity()) {
        message.textContent = "Gib für " + layerStyles[id].label + " einen Schraffurabstand ab 0,1 mm ein.";
        return;
      }
      if (!Number.isFinite(angle)) {
        message.textContent = "Gib für " + layerStyles[id].label + " einen Schraffurwinkel in Grad ein.";
        return;
      }
      // Lines must not merge: the centre-to-centre pitch needs at least 1.2 line widths.
      const gap = control("hatch-gap").checked;
      const pitch = gap ? spacing + widths[id] : spacing;
      if (pitch < widths[id] * 1.2) {
        message.textContent = layerStyles[id].label + ": Der Schraffurabstand ist für die Strichstärke " +
          decimals.format(widths[id]) + " mm zu klein (Linienmitte zu Linienmitte mindestens " +
          decimals.format(widths[id] * 1.2) + " mm).";
        return;
      }
      hatch[id] = {spacing: pitch, angle};
    }
    const directUrl = osmMapUrl(bounds);
    const {paperWidth, paperHeight, shape, rotation} = format;
    const polygon = shapePolygon(shape, selection.widthMm, selection.heightMm);
    const center = map.project(selectionCenter, 0);
    const angle = rotation * Math.PI / 180;
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const scale = worldScale;
    const geometry = {
      paperWidth, paperHeight, polygon, hatch, forest, widths, dash, roadStrip, rail, simplify, roadClassesOn: control("road-classes").checked,
      drawBorder: control("draw-border").checked,
      colors: Object.fromEntries(colorIds.map(id => [id, control("color-" + id).value])),
      onPaper: ([x,y]) => (x + paperWidth / 2).toFixed(3) + " " + (y + paperHeight / 2).toFixed(3),
      project(coordinates) {
        if (!coordinates || !coordinates.every(Number.isFinite)) return null;
        const point = map.project(coordinates, 0);
        const x = (point.x - center.x) / scale;
        const y = (point.y - center.y) / scale;
        return [x * cos + y * sin, -x * sin + y * cos];
      }
    };
    // The deck cut-out only matters for the water hatching.
    const useBridges = selectedLayers.includes("water") && control("clear-bridges").checked;
    exportButton.disabled = true;
    try {
      const query = overpassQuery(bounds, selectedLayers, useBridges, enabledSymbols);
      const {layers, bridges, pois} = await loadLayers(query, directUrl, selectedLayers,
        text => { message.textContent = text; });
      geometry.symbols = enabledSymbols.length
        ? symbolPaths(pois, enabledSymbols, symbolSize, geometry) : {byCategory: {}, count: 0};
      geometry.bridgeBlockers = useBridges
        ? bridgeBlockers(bridges, geometry.project, 1000 / selection.ratio) : [];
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
      message.textContent = result.count + " Pfade in den gewählten Ebenen bereit." +
        (result.symbolCount ? " " + result.symbolCount + " Symbolstriche." : "") +
        (selectedLayers.includes("roads") ? " Fuß-/Radwege: " + result.stats.dashLines +
          " Linien in " + result.stats.dashPieces + " Striche zerlegt; Fahrbahnstreifen: " +
          result.stats.stripLines + "." : "") +
        (selectedLayers.includes("roads") && simplify.on ? " Straßennetz vereinfacht: " + result.stats.simplified + " Stücke entfernt." : "") +
        (result.stats.railLines ? " Schienen: " + result.stats.railLines + " Linien." : "") +
        (result.bridgeCuts ? " " + result.bridgeCuts + " Schraffurlinien an Brücken unterbrochen." : "");
    } catch (error) {
      message.textContent = "Export fehlgeschlagen · " + error.message;
      message.scrollIntoView?.({block: "nearest"});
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

  // One checkbox per symbol, grouped by category.
  control("symbol-list").innerHTML = Object.entries(symbolCategories).map(([cat, name]) =>
    '<details><summary>' + name + '</summary>' + symbolCatalog.filter(item => item.cat === cat).map(item =>
      '<label><input type="checkbox" id="sym-' + item.id + '" checked> ' + item.label + '</label>').join("") +
    '</details>').join("");
  const hatchControls = ["buildings", "water", "parks", "meadows", "forest", "landuse"].flatMap(id =>
    ["hatch-spacing-" + id, "hatch-angle-" + id]);
  const formatControls = ["paper", "orientation", "width", "height", "shape", "rotation", "paper-margin",
    ...hatchControls, "forest-mode", "forest-sym-spacing", "forest-sym-size", "symbol-size", "dash-length", "dash-gap",
    "rw-autobahn", "rw-haupt", "rw-land", "rw-neben", "rw-wohn", "rail-gauge", "rail-tie", "rail-tie-length", "clean-length", "ui-mode"];
  const drawingControls = ["draw-border", "clean-roads", "clean-service", "clear-bridges", ...Object.keys(landuseTypes).map(id => "lu-" + id),
    ...Object.keys(layerStyles).map(id => "layer-" + id), "layer-symbols",
    ...symbolCatalog.map(item => "sym-" + item.id), "road-classes", "road-fill", "hatch-gap", "show-help"];
  const settingIds = [...formatControls, ...drawingControls, "theme",
    ...colorIds.map(id => "color-" + id), ...colorIds.map(id => "width-" + id)];

  function updateDrawingOptions() {
    control("border-preview").setAttribute("visibility",
      control("draw-border").checked ? "visible" : "hidden");
    saveView();
  }

  for (const id of formatControls) {
    // Settings saved before per-layer hatching had one shared spacing; it becomes
    // the starting value of every area layer. The angle starts at the old 45°.
    const legacy = id.startsWith("hatch-spacing-") ? view.settings?.["hatch-spacing"] : undefined;
    // Stand 21/22 had one green layer; its values start all three new ones.
    const green = ["parks", "meadows", "forest"].some(g => id.endsWith("-" + g))
      ? view.settings?.[id.replace(/-(parks|meadows|forest)$/, "-green")] : undefined;
    const saved = view.settings?.[id];
    if (typeof saved === "string") control(id).value = saved;
    else if (typeof green === "string") control(id).value = green;
    else if (typeof legacy === "string") control(id).value = legacy;
    control(id).addEventListener("input", updateFormat);
  }
  control("pen-colors").innerHTML = colorSlots.map(([id, label, width]) =>
    '<div class="pen"><span>' + label + '</span><input type="color" id="color-' + id +
    '" aria-label="Farbe ' + label + '"><input type="number" id="width-' + id +
    '" min="0.05" step="0.05" value="' + width + '" aria-label="Strichstärke ' + label + ' in mm"></div>').join("");
  for (const [id] of colorSlots) {
    const savedWidth = view.settings?.["width-" + id];
    if (typeof savedWidth === "string" && savedWidth !== "") control("width-" + id).value = savedWidth;
    control("width-" + id).addEventListener("input", saveView);
  }
  // Theme list and colours. A saved theme restores its colours; colours edited by
  // hand are saved separately and shown as "Eigene".
  control("theme").innerHTML = Object.entries(themes).map(([key, {label}]) =>
    '<option value="' + key + '">' + label + '</option>').join("") +
    '<option value="custom">Eigene</option>';
  function applyTheme(key) {
    for (const id of colorIds) control("color-" + id).value = themes[key][id];
  }
  applyTheme("osm");
  control("theme").value = "osm";
  const savedTheme = view.settings?.theme;
  if (typeof savedTheme === "string" && (savedTheme in themes || savedTheme === "custom")) {
    control("theme").value = savedTheme;
    if (savedTheme in themes) applyTheme(savedTheme);
  }
  for (const id of colorIds) {
    const savedColor = view.settings?.["color-" + id];
    if (control("theme").value === "custom" && /^#[0-9a-f]{6}$/i.test(savedColor)) {
      control("color-" + id).value = savedColor;
    }
    control("color-" + id).addEventListener("input", () => {
      control("theme").value = "custom";
      syncGallery();
      saveView();
    });
  }
  // Gallery: a small plotter-style sample map per theme, drawn in that theme's pen colours.
  function themePreview(key) {
    const t = themes[key];
    const hatch = (name, color, angle = 45) => '<pattern id="tp-' + key + '-' + name +
      '" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(' + angle + ')">' +
      '<line x1="0" y1="0" x2="0" y2="2.6" stroke="' + color + '" stroke-width=".7"/></pattern>';
    const fill = name => 'url(#tp-' + key + '-' + name + ')';
    return '<svg viewBox="0 0 120 76" role="img" aria-hidden="true"><defs>' +
      hatch("parks", t.parks) + hatch("meadows", t.meadows, 135) + hatch("water", t.water) +
      hatch("buildings", t.buildings) + '</defs>' +
      '<rect x="6" y="6" width="42" height="26" fill="' + fill("parks") + '" stroke="' + t.parks + '" stroke-width=".8"/>' +
      '<rect x="52" y="6" width="30" height="16" fill="' + fill("meadows") + '" stroke="' + t.meadows + '" stroke-width=".8"/>' +
      [[92, 14], [104, 10], [100, 22], [112, 20]].map(([x, y]) =>
        '<circle cx="' + x + '" cy="' + y + '" r="4" fill="none" stroke="' + t.forest + '" stroke-width=".9"/>').join("") +
      '<path d="M0 54 C30 44 60 60 120 46 L120 58 C60 70 30 56 0 66 Z" fill="' + fill("water") +
        '" stroke="' + t.water + '" stroke-width=".8"/>' +
      [[8, 38, 14, 10], [26, 38, 12, 10], [42, 36, 16, 8]].map(([x, y, w, h]) =>
        '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill("buildings") +
        '" stroke="' + t.buildings + '" stroke-width=".8"/>').join("") +
      '<path d="M0 34 L120 34" stroke="' + t["road-haupt"] + '" stroke-width="2.4" fill="none"/>' +
      '<path d="M62 0 L62 76" stroke="' + t["road-neben"] + '" stroke-width="1.6" fill="none"/>' +
      '<path d="M84 34 L84 76" stroke="' + t["road-wohn"] + '" stroke-width="1" fill="none"/>' +
      '<path d="M66 38 L116 38" stroke="' + t["road-fuss"] + '" stroke-width=".9" stroke-dasharray="3 2" fill="none"/>' +
      '<path d="M0 72 L120 72 M0 74 L120 74" stroke="' + t["rail-tram"] + '" stroke-width=".7" fill="none"/>' +
      '</svg>';
  }
  const galleryEl = control("theme-gallery");
  galleryEl.innerHTML = Object.entries(themes).map(([key, {label}]) =>
    '<button type="button" data-theme="' + key + '" aria-pressed="false">' + themePreview(key) +
    '<span>' + label + '</span></button>').join("");
  function syncGallery() {
    for (const button of galleryEl.querySelectorAll("button")) {
      button.setAttribute("aria-pressed", String(button.dataset.theme === control("theme").value));
    }
  }
  galleryEl.addEventListener("click", event => {
    const button = event.target.closest("button[data-theme]");
    if (!button) return;
    control("theme").value = button.dataset.theme;
    control("theme").dispatchEvent(new Event("change"));
  });
  control("theme").addEventListener("change", () => {
    if (control("theme").value in themes) applyTheme(control("theme").value);
    syncGallery();
    saveView();
  });
  syncGallery();
  for (const id of drawingControls) {
    const savedFlag = view.settings?.[id];
    const oldGreen = /^layer-(parks|meadows|forest)$/.test(id) ? view.settings?.["layer-green"] : undefined;
    if (typeof savedFlag === "boolean") control(id).checked = savedFlag;
    else if (typeof oldGreen === "boolean") control(id).checked = oldGreen;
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
  updateFormat();
  updateDrawingOptions();
  // ---- Explanations for every field (shown under the field; can be switched off) ----
  const HELP = {
    "ui-mode": "Hell oder Dunkel. „Automatisch“ folgt der Einstellung deines Systems. Die Karte im Hintergrund wird im dunklen Modus nur abgedunkelt, der Export bleibt davon unberührt.",
    "show-help": "Blendet diese Erklärungen unter den Feldern ein oder aus.",
    paper: "Papiergröße, auf der geplottet wird. „Karte“ ist ein kleines Testformat, A2 ist das Ziel für die Stadtkarte.",
    orientation: "Querformat = breiter als hoch, Hochformat = höher als breit.",
    width: "Eigene Papierbreite in Millimetern (nur bei „Benutzerdefiniert“).",
    height: "Eigene Papierhöhe in Millimetern (nur bei „Benutzerdefiniert“).",
    shape: "Form des Kartenausschnitts auf dem Papier. Alle Linien werden an dieser Form abgeschnitten.",
    rotation: "Dreht die Karte im Ausschnitt (0–359°). Das Papier bleibt stehen, Symbole bleiben aufrecht.",
    bounds: "Die Kartengrenzen des Rahmens als West, Süd, Ost, Nord. Du kannst Werte einfügen und mit „Zu Grenzen verschieben“ anspringen.",
    copy: "Kopiert die aktuellen Grenzen des Rahmens in das Feld und in die Zwischenablage.",
    paste: "Fügt Grenzen aus der Zwischenablage in das Feld ein.",
    move: "Verschiebt den Rahmen auf die eingegebenen Grenzen. Der Maßstab bleibt gleich.",
    fit: "Passt den Rahmen an den gerade sichtbaren Kartenausschnitt an.",
    show: "Springt in der Karte zum Rahmen, falls du ihn aus dem Blick verloren hast.",
    preset: "Fertige Maßstäbe. Du kannst den Maßstab auch durch Ziehen am Größen-Griff des Rahmens ändern.",
    "scale-from-map": "Berechnet den Maßstab aus dem Kartenzoom, so wie die Karte gerade angezeigt wird.",
    "paper-margin": "Weißer Rand um die Zeichnung in Millimetern. Verkleinert die nutzbare Plotfläche, nicht den Maßstab.",
    "draw-border": "Zeichnet den Rand der gewählten Form als eigene Ebene „Umrandung“.",
    "clean-roads": "Entfernt kurze Stichstraßen und Wegstücke (kürzer als der Wert darunter), die nur an einem Ende an das Netz anschließen. Das spart Plotzeit.",
    "clean-length": "Länge auf dem Papier in Millimetern. Kürzere Stichstraßen und lose Stücke werden entfernt. 0 = nichts entfernen.",
    "clean-service": "Lässt Zufahrten, Hofeinfahrten und Parkplatzwege (OSM: service) ganz weg.",
    "layer-landuse": "Zusätzliche Flächen aus OSM als Umriss mit Schraffur. Welche Arten, wählst du in der Liste darunter. Echte Satellitendaten werden nicht verwendet.",
    "lu-allotments": "Kleingartenanlagen.",
    "lu-cemetery": "Friedhöfe.",
    "lu-sports": "Sportplätze, Sportanlagen und Spielplätze.",
    "lu-farmland": "Ackerland, Obstplantagen, Weinberge und Hofflächen.",
    "lu-industrial": "Gewerbe-, Industrie- und Handelsflächen.",
    "lu-residential": "Wohngebiete als große Fläche. Bedeckt in Städten schnell alles.",
    "lu-other": "Brachflächen, Baustellen und Steinbrüche.",
    "clear-bridges": "Spart die Wasserschraffur unter Brücken aus, damit die Brücke frei bleibt.",
    "layer-roads": "Straßen und Wege als Linien oder Streifen. Fuß- und Radwege sind gestrichelt.",
    "layer-rail": "Bahngleise und Tram. Tram wird als Doppellinie gezeichnet, Bahn als Linie mit Schwellen.",
    "layer-buildings": "Gebäude als Umriss mit Schraffur. Innenhöfe bleiben frei.",
    "layer-water": "Seen, Flüsse und Bäche. Flächen werden schraffiert, Flussmittellinien bleiben Linien.",
    "layer-parks": "Parks und Gärten als Umriss mit Schraffur.",
    "layer-meadows": "Wiesen und Freiflächen als Umriss mit Schraffur.",
    "layer-forest": "Wald, wahlweise mit Baumsymbolen, Schraffur oder beidem.",
    "layer-symbols": "Kleine Symbole für Kirchen, Bahnhöfe, Parkplätze usw. Welche, wählst du in der Liste darunter.",
    "symbol-size": "Kantenlänge eines Symbols auf dem Papier in Millimetern. Gleiche Symbole halten das 1,6-fache davon Abstand.",
    theme: "Stiftfarben-Satz. Ein Klick auf eine Karte in der Galerie setzt alle Farben. Eigene Änderungen ergeben „Eigene“.",
    "road-classes": "Jede Straßenklasse bekommt eine eigene Ebene mit eigener Stiftfarbe und Strichstärke. Aus: alle Straßen in einer Ebene.",
    "dash-length": "Länge eines Strichs bei Fuß- und Radwegen in Millimetern.",
    "dash-gap": "Lücke zwischen zwei Strichen bei Fuß- und Radwegen in Millimetern.",
    "road-fill": "Zeichnet Straßen als Streifen aus Parallelstrichen statt als einzelne Mittellinie. Aus: nur Mittellinien.",
    "rw-autobahn": "Breite des Straßenstreifens auf dem Papier (Abstand der äußeren Striche). Nicht die Stiftbreite. 0 = nur Mittellinie.",
    "rw-haupt": "Breite des Straßenstreifens auf dem Papier (Abstand der äußeren Striche). Nicht die Stiftbreite. 0 = nur Mittellinie.",
    "rw-land": "Breite des Straßenstreifens auf dem Papier (Abstand der äußeren Striche). Nicht die Stiftbreite. 0 = nur Mittellinie.",
    "rw-neben": "Breite des Straßenstreifens auf dem Papier (Abstand der äußeren Striche). Nicht die Stiftbreite. 0 = nur Mittellinie.",
    "rw-wohn": "Breite des Straßenstreifens auf dem Papier (Abstand der äußeren Striche). Nicht die Stiftbreite. 0 = nur Mittellinie.",
    "rail-gauge": "Abstand der zwei Linien, die eine Tram darstellen, in Millimetern.",
    "rail-tie": "Abstand der Querstriche (Schwellen) bei Bahnstrecken in Millimetern.",
    "rail-tie-length": "Länge eines Querstrichs (Schwelle) in Millimetern.",
    "hatch-gap": "Aus: Der Schraffurabstand gilt von Linienmitte zu Linienmitte. An: Er ist der freie Zwischenraum, die Strichstärke wird addiert.",
    "forest-mode": "Baumsymbole, Schraffur oder beides für Wälder.",
    "forest-sym-spacing": "Abstand der Baumsymbole im Wald in Millimetern (mindestens Symbolgröße plus Strichstärke).",
    "forest-sym-size": "Größe eines Baumsymbols in Millimetern.",
    "export-svg": "Lädt jetzt erst die OSM-Daten, rechnet alles und erzeugt genau eine SVG mit benannten Ebenen."
  };
  for (const id of ["buildings", "water", "parks", "meadows", "forest", "landuse"]) {
    HELP["hatch-spacing-" + id] = "Abstand der Schraffurlinien in Millimetern. Er muss mindestens das 1,2-fache der Strichstärke der Ebene sein.";
    HELP["hatch-angle-" + id] = "Richtung der Schraffur auf dem Papier, im Uhrzeigersinn von der Waagerechten. 45° ist die Diagonale.";
  }
  for (const [id, text] of Object.entries(HELP)) {
    const el = control(id);
    if (!el) continue;
    el.title = text;
    if (id === "export-svg") continue;  // the sticky export bar stays compact
    const note = document.createElement("small");
    note.className = "help";
    note.textContent = text;
    (el.closest("label") || el).after(note);
  }
  for (const el of document.querySelectorAll("#pen-colors .pen input")) {
    el.title = el.type === "color" ? "Stiftfarbe dieser Ebene" : "Strichstärke dieses Stifts in Millimetern. Sie geht in die Abstandsberechnung ein.";
  }
  function applyView() {
    const mode = control("ui-mode").value;
    const dark = mode === "dark" || (mode === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
    document.documentElement.dataset.mode = dark ? "dark" : "light";
    control("controls").classList.toggle("nohelp", !control("show-help").checked);
  }
  control("ui-mode").addEventListener("change", () => { applyView(); saveView(); });
  control("show-help").addEventListener("change", () => { applyView(); saveView(); });
  matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", applyView);
  applyView();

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


KARTE_EN = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>
:root { color-scheme: light; --bg: #ffffff; --fg: #1c2420; --muted: #526055; --card: #ffffff;
  --line: #d0d4da; --line-strong: #aeb8b1; --field: #ffffff; --map-bg: #e8eee8; --accent: #1f78c1;
  --help: #3d5a80; }
:root[data-mode="dark"] { color-scheme: dark; --bg: #14181d; --fg: #e6e9ee; --muted: #a3adb8; --card: #1d232a;
  --line: #3a434d; --line-strong: #56616d; --field: #252c34; --map-bg: #1b2026; --accent: #5aa9e6;
  --help: #8fb4dd; }
html, body { height: 100%; }
body { margin: 0; font-family: system-ui, sans-serif; background: var(--bg); color: var(--fg); }
#workspace { display: grid; grid-template-columns: minmax(200px, 270px) minmax(0, 1fr);
  gap: 14px; align-items: stretch; height: 100vh; }
#canvas { position: relative; height: 100vh; overflow: hidden; }
#controls { height: 100vh; overflow-y: auto; box-sizing: border-box; scrollbar-gutter: stable; }
:root[data-mode="dark"] .leaflet-tile-pane { filter: invert(1) hue-rotate(180deg) brightness(.92) contrast(.9); }
@media (max-width: 550px) {
  #workspace { grid-template-columns: 1fr; height: auto; }
  #controls { height: auto; max-height: 80vh; }
  #canvas { height: 480px; }
}
.handle { position: absolute; z-index: 490; transform: translate(-50%, -50%);
  color: #382015; background: #fff3e9; border: 2px solid #ee7832;
  width: 29px; height: 29px; border-radius: 50%; touch-action: none; }
#drag-center { cursor: move; }
#drag-size { cursor: nwse-resize; }

#map { position: absolute; inset: 0; background: var(--map-bg); }
#controls { display: flex; flex-direction: column; gap: 7px; padding: 0 4px; }
#controls label { font-size: 13px; font-weight: 600; }
#controls h2 { font-size: 17px; margin: 5px 0 0; }
#controls small { color: var(--muted); }
#controls small.help { color: var(--help); font-size: 12px; line-height: 1.35; grid-column: 1 / -1; display: block; }
#controls.nohelp small.help { display: none; }
[hidden] { display: none !important; }
#theme-gallery { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 6px 0 10px; }
#theme-gallery button { display: grid; gap: 4px; padding: 4px; border: 2px solid var(--line); border-radius: 8px;
  background: var(--card); cursor: pointer; font: inherit; font-size: 12px; font-weight: 600; text-align: left; color: var(--fg); }
#theme-gallery button:hover { border-color: var(--line-strong); }
#theme-gallery button[aria-pressed="true"] { border-color: var(--accent); box-shadow: 0 0 0 1px var(--accent); }
#theme-gallery svg { width: 100%; height: auto; display: block; border-radius: 4px; background: #fff; border: 1px solid var(--line); }
#custom-size { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; }
#custom-size[hidden] { display: none; }
#custom-size input { width: 100%; box-sizing: border-box; }
#plot-area { font-weight: 700; }
#drawing { display: grid; gap: 7px; }
#drawing label { display: flex; align-items: center; gap: 6px; }
#drawing input[type="number"] { width: 70px; }
#drawing p { margin: 0; font-size: 13px; }
#pen-colors { display: grid; grid-template-columns: 1fr; gap: 4px; }
#pen-colors .pen { display: grid; grid-template-columns: minmax(0, 1fr) 40px 62px; align-items: center; gap: 6px; }
#pen-colors .pen span { font-weight: 500; overflow-wrap: anywhere; }
#pen-colors .pen input[type="number"] { width: 100%; box-sizing: border-box; }
#pen-colors input[type="color"] { width: 36px; height: 26px; padding: 1px; }
#drawing fieldset.hatch { display: grid; grid-template-columns: 1fr 1fr; gap: 5px;
  margin: 0; padding: 4px 6px 6px; border: 1px solid var(--line); border-radius: 5px; }
#drawing fieldset.hatch legend { font-size: 13px; font-weight: 600; padding: 0 4px; }
#drawing fieldset.hatch label { display: grid; gap: 2px; font-weight: 500; }
#symbol-list details { margin: 2px 0; }
#symbol-list summary { font-size: 13px; font-weight: 600; cursor: pointer; }
#symbol-list label { font-weight: 500; }
#drawing fieldset.hatch input[type="number"] { width: 100%; box-sizing: border-box; }

#controls input, #controls select, #controls button {
  font: inherit; padding: 5px 7px; border: 1px solid var(--line-strong); border-radius: 5px;
  background: var(--field); color: var(--fg);
}
#controls button { cursor: pointer; }
#export-bar { position: sticky; bottom: 0; z-index: 5; display: grid; gap: 6px; margin-top: auto;
  padding: 8px 0 8px; background: var(--bg); border-top: 1px solid var(--line); }
#export-bar #export-svg { background: var(--accent); color: #fff; border-color: var(--accent); font-weight: 700; padding: 8px; }
#export-bar #export-svg:disabled { opacity: .6; cursor: progress; }
#export-bar #export-status { margin: 0; font-size: 12px; max-height: 6.5em; overflow-y: auto; }
#download-svg { display: block; text-align: center; padding: 8px; border-radius: 6px; font-weight: 700;
  text-decoration: none; background: #2e7d46; color: #fff; }
#download-svg:hover { background: #256b3b; }
#svg-source summary { font-size: 12px; cursor: pointer; }
#svg-text { width: 100%; box-sizing: border-box; }
#bounds { width: 100%; box-sizing: border-box; }
#notice { font-size: 13px; margin: 0; }
#frame { position: absolute; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 450; }
#status {
  position: absolute; left: 12px; bottom: 28px; z-index: 500;
  background: var(--card); color: var(--fg); padding: 7px 10px; border-radius: 6px;
  font-size: 13px; pointer-events: none;
}
</style>
</head>
<body>
<div id="workspace">
<aside id="controls" aria-label="Plot settings">
  <h2>View</h2>
  <label for="ui-mode">Interface appearance</label>
  <select id="ui-mode"><option value="auto">Automatic (follow system)</option>
    <option value="light">Light</option><option value="dark">Dark</option></select>
  <label><input id="show-help" type="checkbox" checked> Show explanations for the fields</label>
  <h2>Plot format</h2>
  <label for="paper">Format</label>
  <select id="paper">
    <option value="card">Card</option><option>A5</option><option>A4</option>
    <option>A3</option><option>A2</option><option value="custom">Custom</option>
  </select>
  <label for="orientation">Orientation</label>
  <select id="orientation"><option value="Querformat">Landscape</option><option value="Hochformat">Portrait</option></select>
  <div id="custom-size" hidden>
    <label>Width (mm)<input type="number" id="width" min="1" value="150"></label>
    <label>Height (mm)<input type="number" id="height" min="1" value="100"></label>
  </div>
  <label for="shape">Shape</label>
  <select id="shape"><option value="Rechteck">Rectangle</option><option value="Abgerundet">Rounded</option>
    <option value="Kreis">Circle</option><option value="Quadrat">Square</option><option value="Hexagon">Hexagon</option></select>
  <label for="rotation">Map rotation · <output id="degrees">0°</output></label>
  <input type="range" id="rotation" min="0" max="359" value="0">
  <div id="plot-area"></div>
  <small>Required plot area · width × height</small>
  <h2>Map section</h2>
  <input id="bounds" placeholder="West, South, East, North" aria-label="Map bounds">
  <button id="copy">Copy bounds</button>
  <button id="paste">Paste bounds</button>
  <button id="move" title="Center on the entered bounds, keep the zoom">Move to bounds</button>
  <button id="fit">Fit visible map</button>
  <button id="show">Show frame on map</button>
  <p id="notice" role="status"></p>
  <h2>Scale</h2>
  <label for="preset">Preset</label>
  <select id="preset">
    <option value="">Choose scale …</option>
    <option value="5000">1:5,000</option><option value="10000">1:10,000</option>
    <option value="14286">1:14,286</option><option value="25000">1:25,000</option>
    <option value="50000">1:50,000</option>
  </select>
  <button id="scale-from-map">Scale from map</button>
  <section id="drawing" aria-labelledby="drawing-heading">
    <h2 id="drawing-heading">Drawing</h2>
    <p>Map data · OpenStreetMap</p>
    <label for="paper-margin">Paper margin (mm)
      <input id="paper-margin" type="number" min="0" step="any" value="0">
    </label>
    <label><input id="draw-border" type="checkbox"> Draw border</label>
    <p id="drawing-area"></p>
    <label><input id="clean-roads" type="checkbox" checked> Simplify road network</label>
    <label for="clean-length">Dead-end roads shorter than (mm)
      <input id="clean-length" type="number" min="0" step="any" value="3"></label>
    <label><input id="clean-service" type="checkbox"> Omit service roads and parking aisles</label>
    <label><input id="clear-bridges" type="checkbox" checked> Leave water hatching open at bridges</label>
    <small>The bridge option keeps the water hatching free under bridges. The simplification applies to the "Roads and paths" layer.</small>
    <h2>SVG layers</h2>
    <label><input id="layer-roads" type="checkbox" checked> Roads and paths</label>
    <label><input id="layer-rail" type="checkbox" checked> Rails and tram</label>
    <label><input id="layer-buildings" type="checkbox"> Buildings</label>
    <label><input id="layer-water" type="checkbox" checked> Water</label>
    <label><input id="layer-parks" type="checkbox"> Parks and gardens</label>
    <label><input id="layer-meadows" type="checkbox"> Meadows and open land</label>
    <label><input id="layer-forest" type="checkbox"> Forest</label>
    <label><input id="layer-landuse" type="checkbox"> Additional land use (OSM)</label>
    <details id="landuse-types">
      <summary>Which land use?</summary>
      <label><input id="lu-allotments" type="checkbox" checked> Allotments</label>
      <label><input id="lu-cemetery" type="checkbox" checked> Cemeteries</label>
      <label><input id="lu-sports" type="checkbox" checked> Sports fields and playgrounds</label>
      <label><input id="lu-farmland" type="checkbox"> Farmland, orchards, vineyards</label>
      <label><input id="lu-industrial" type="checkbox"> Commercial and industrial</label>
      <label><input id="lu-residential" type="checkbox"> Residential areas</label>
      <label><input id="lu-other" type="checkbox"> Brownfield and construction</label>
    </details>
    <label><input id="layer-symbols" type="checkbox" checked> Symbols (churches, stations …)</label>
    <h2>Symbols</h2>
    <label for="symbol-size">Symbol size (mm)
      <input id="symbol-size" type="number" min="1" step="any" value="3.5"></label>
    <small>Symbols stay upright on the paper, even when the map is rotated. Identical symbols keep at least 1.6x their size apart.</small>
    <div id="symbol-list"></div>
    <h2>Pen colors</h2>
    <div id="theme-gallery" role="group" aria-label="Themes"></div>
    <label for="theme">Theme</label>
    <select id="theme"></select>
    <div id="pen-colors"></div>
    <label><input id="road-classes" type="checkbox" checked> Color roads by class</label>
    <label for="dash-length">Footpaths and cycle paths dashed · dash length (mm)
      <input id="dash-length" type="number" min="0.3" step="any" value="1.6"></label>
    <label for="dash-gap">Gap (mm)
      <input id="dash-gap" type="number" min="0.3" step="any" value="1"></label>
    <small>Footpaths and cycle paths are always written as individual dashes (real paths, no stroke-dasharray).</small>
    <label><input id="road-fill" type="checkbox" checked> Fill carriageways as strips (parallel lines)</label>
    <small>Carriageway width on the paper in mm (centre of the outer lines). 0 = centre line only. The number of lines follows from the line width of the class (spacing at least 1.2x).</small>
    <label for="rw-autobahn">Motorway, expressway (mm)
      <input id="rw-autobahn" type="number" min="0" step="any" value="2.4"></label>
    <label for="rw-haupt">Main road (mm)
      <input id="rw-haupt" type="number" min="0" step="any" value="1.8"></label>
    <label for="rw-land">Secondary road (mm)
      <input id="rw-land" type="number" min="0" step="any" value="1.5"></label>
    <label for="rw-neben">Minor road (mm)
      <input id="rw-neben" type="number" min="0" step="any" value="1.2"></label>
    <label for="rw-wohn">Residential street, access road (mm)
      <input id="rw-wohn" type="number" min="0" step="any" value="0.9"></label>
    <label for="rail-gauge">Tram: distance between the two rail lines (mm)
      <input id="rail-gauge" type="number" min="0.3" step="any" value="1"></label>
    <label for="rail-tie">Railway: sleeper spacing (mm)
      <input id="rail-tie" type="number" min="0.5" step="any" value="2.2"></label>
    <label for="rail-tie-length">Railway: sleeper length (mm)
      <input id="rail-tie-length" type="number" min="0.4" step="any" value="1.6"></label>
    <small>Tram = two parallel lines, railway = one line with cross ticks. This keeps both clearly distinct from roads (filled strips).</small>
    <small>Each pen color has a line width (mm). It is written into the SVG as the stroke width and is used in the spacing calculation. Identical colors are one pen and take the largest value. The color is set as the stroke color in every layer so that plotter software can assign a pen to each layer.</small>
    <label><input id="hatch-gap" type="checkbox"> Treat hatch spacing as free gap (line width is added)</label>
    <h2>Hatching per area</h2>
    <small>Angle: direction of the lines on the paper, clockwise from horizontal (45° = the previous diagonal).</small>
    <fieldset class="hatch" id="hatch-buildings"><legend>Buildings</legend>
      <label for="hatch-spacing-buildings">Spacing (mm)
        <input id="hatch-spacing-buildings" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-buildings">Angle (°)
        <input id="hatch-angle-buildings" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-water"><legend>Water</legend>
      <label for="hatch-spacing-water">Spacing (mm)
        <input id="hatch-spacing-water" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-water">Angle (°)
        <input id="hatch-angle-water" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-parks"><legend>Parks and gardens</legend>
      <label for="hatch-spacing-parks">Spacing (mm)
        <input id="hatch-spacing-parks" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-parks">Angle (°)
        <input id="hatch-angle-parks" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-meadows"><legend>Meadows and open land</legend>
      <label for="hatch-spacing-meadows">Spacing (mm)
        <input id="hatch-spacing-meadows" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-meadows">Angle (°)
        <input id="hatch-angle-meadows" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-forest"><legend>Forest</legend>
      <label for="forest-mode" style="grid-column: 1 / -1">Display
        <select id="forest-mode"><option value="symbols">Tree symbols</option>
          <option value="hatch">Hatching</option><option value="both">Symbols and hatching</option></select></label>
      <label for="forest-sym-spacing">Symbol spacing (mm)
        <input id="forest-sym-spacing" type="number" min="1.5" step="any" value="7"></label>
      <label for="forest-sym-size">Symbol size (mm)
        <input id="forest-sym-size" type="number" min="0.8" step="any" value="2.4"></label>
      <label for="hatch-spacing-forest">Spacing (mm)
        <input id="hatch-spacing-forest" type="number" min="0.1" step="any" value="2"></label>
      <label for="hatch-angle-forest">Angle (°)
        <input id="hatch-angle-forest" type="number" step="any" value="45"></label>
    </fieldset>
    <fieldset class="hatch" id="hatch-landuse"><legend>Additional land use</legend>
      <label for="hatch-spacing-landuse">Spacing (mm)
        <input id="hatch-spacing-landuse" type="number" min="0.1" step="any" value="3"></label>
      <label for="hatch-angle-landuse">Angle (°)
        <input id="hatch-angle-landuse" type="number" step="any" value="135"></label>
    </fieldset>
  </section>
  <details id="svg-source" hidden>
    <summary>SVG source to copy</summary>
    <textarea id="svg-text" aria-label="SVG source" rows="4" readonly></textarea>
  </details>
  <div id="export-bar">
    <button id="export-svg" type="button">Export SVG</button>
    <p id="export-status" role="status" aria-live="polite" style="overflow-wrap: anywhere; user-select: text"></p>
    <a id="download-svg" download="city-map.svg" hidden>Download SVG</a>
  </div>
</aside>
<div id="canvas">
<div id="map" aria-label="Map for choosing the motif"></div>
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
<button type="button" class="handle" id="drag-center" aria-label="Move frame" title="Move frame">✥</button>
<button type="button" class="handle" id="drag-size" aria-label="Enlarge or shrink frame" title="Enlarge or shrink frame">↘</button>
<div id="status">Loading map …</div>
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
    // The map stays usable without browser storage.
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
  const decimals = new Intl.NumberFormat("en-US", { maximumFractionDigits: 3 });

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
    const meters = new Intl.NumberFormat("en-US", { maximumFractionDigits: 0 });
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
    status.textContent = tileError ? "Map tiles could not be loaded completely." :
      meters.format(groundWidth) + " × " + meters.format(groundHeight) + " m" + diameter +
      " · approx. " + decimals.format(area) + " km² · " + coord.lat.toFixed(5) + ", " +
      coord.lng.toFixed(5) + " · 1:" + meters.format(ratio) + " · " +
      decimals.format(1000 / ratio) + " mm/m";
  }

  function parseBounds(raw) {
    const values = raw.trim().split(/[ ,;]+/).map(Number);
    const [west, south, east, north] = values;
    if (values.length !== 4 || !values.every(Number.isFinite) ||
        west < -180 || east > 180 || south < -85 || north > 85 ||
        west >= east || south >= north) {
      throw new Error("Enter four values: west, south, east, north. Use a dot for decimals.");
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
      notice.textContent = "Map bounds copied.";
    } catch {
      notice.textContent = "Map bounds selected in the field. Copy with Ctrl+C.";
    }
  };

  document.getElementById("paste").onclick = async () => {
    try {
      if (!boundsInput.value.trim()) {
        try {
          boundsInput.value = await navigator.clipboard.readText();
        } catch {
          boundsInput.focus();
          notice.textContent = "Paste the map bounds into the field with Ctrl+V.";
          return;
        }
      }
      fitInFrame(parseBounds(boundsInput.value));
      showSelection();
      notice.textContent = "Map bounds fitted.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };

  document.getElementById("move").onclick = () => {
    try {
      selectionCenter = parseBounds(boundsInput.value).getCenter();
      commitSelection();
      map.panTo(selectionCenter);
      notice.textContent = "Map section centered on the entered bounds.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };

  document.getElementById("fit").onclick = () => {
    fitInFrame(map.getBounds());
    notice.textContent = "The previously visible map now lies inside the selection frame.";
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
    notice.textContent = "Frame size and scale taken from the current map view.";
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
    control("drawing-area").textContent = "Drawing area inside the margin: " +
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
  // clipRange returns the part of a-b inside a convex polygon (counter-clockwise
  // in the sense of the frame polygons) as parameters [enter, leave] along a-b.
  function clipRange(a, b, polygon) {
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
    return [enter, leave];
  }

  function clipSegment(a, b, polygon) {
    const range = clipRange(a, b, polygon);
    if (!range) return null;
    const [enter, leave] = range;
    return [[a[0] + enter * (b[0] - a[0]), a[1] + enter * (b[1] - a[1])],
      [a[0] + leave * (b[0] - a[0]), a[1] + leave * (b[1] - a[1])]];
  }

  // Remove the parts of a-b that lie inside any blocker polygon (bridge decks).
  function subtractBlockers(a, b, blockers) {
    const cuts = [];
    for (const polygon of blockers) {
      const range = clipRange(a, b, polygon);
      if (range) cuts.push(range);
    }
    if (!cuts.length) return {pieces: [[a, b]], cut: false};
    cuts.sort((x, y) => x[0] - y[0]);
    const at = t => [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])];
    const pieces = [];
    let from = 0;
    for (const [enter, leave] of cuts) {
      if (enter > from) pieces.push([at(from), at(enter)]);
      from = Math.max(from, leave);
    }
    if (from < 1) pieces.push([at(from), b]);
    return {pieces, cut: true};
  }

  function bridgeWidth(tags) {
    const given = Number.parseFloat(String(tags.width).replace(",", "."));
    if (given > 0 && given < 100) return given;
    const byType = {motorway: 12, trunk: 12, primary: 9, secondary: 8, tertiary: 7,
      residential: 7, unclassified: 7, living_street: 6, service: 4, track: 3,
      footway: 3, path: 3, cycleway: 3, pedestrian: 4, steps: 2,
      rail: 5, light_rail: 5, tram: 4, subway: 5, narrow_gauge: 4};
    return byType[tags.highway || tags.railway] ?? 6;
  }

  // One rectangle per bridge segment, as wide as the deck and extended by half
  // a deck width at both ends so bends leave no gaps. Same winding as the frame.
  function bridgeBlockers(bridges, project, mmPerMeter) {
    const blockers = [];
    for (const {tags, geometry} of bridges) {
      const points = geometry.map(point => project(point));
      if (points.some(point => !point)) continue;
      const half = Math.max(0.3, bridgeWidth(tags) / 2 * mmPerMeter);
      for (let i = 1; i < points.length; i++) {
        const [ax, ay] = points[i - 1];
        const [bx, by] = points[i];
        const length = Math.hypot(bx - ax, by - ay);
        if (length < 1e-9) continue;
        const ux = (bx - ax) / length;
        const uy = (by - ay) / length;
        const nx = -uy;
        const ny = ux;
        const p = [ax - ux * half, ay - uy * half];
        const q = [bx + ux * half, by + uy * half];
        const quad = [[p[0] + nx * half, p[1] + ny * half], [q[0] + nx * half, q[1] + ny * half],
          [q[0] - nx * half, q[1] - ny * half], [p[0] - nx * half, p[1] - ny * half]];
        const area = quad.reduce((sum, [x, y], k) => {
          const [x2, y2] = quad[(k + 1) % quad.length];
          return sum + x * y2 - x2 * y;
        }, 0);
        blockers.push(area < 0 ? quad.reverse() : quad);
      }
    }
    return blockers;
  }

  // Pen colours per layer. "Standard" is the palette used before themes existed.
  const themes = {
    // Pen colours derived from the hues of the standard OpenStreetMap map, darkened
    // so they read as lines on white paper: orange houses, green parks, blue water.
    osm: {label: "OSM Original", landuse: "#b8a06a", roads: "#6b625a", buildings: "#e0832e", water: "#4a9fd4",
      parks: "#3da35d", meadows: "#8fcf5a", forest: "#2e7d46", border: "#3a3a3a",
      "sym-verkehr": "#1f78c1", "sym-kultur": "#8a5a1c", "sym-freizeit": "#2f9a52",
      "sym-gesundheit": "#c23b3b"},
    standard: {label: "Classic", roads: "#222222", buildings: "#8c5749", water: "#256db0",
      parks: "#477840", meadows: "#6a9a3c", forest: "#2f5a2c", border: "#222222"},
    schwarz: {label: "Black (one pen)", roads: "#111111", buildings: "#111111", water: "#111111",
      parks: "#111111", meadows: "#111111", forest: "#111111", border: "#111111"},
    blueprint: {label: "Blueprint", roads: "#0b2a5b", buildings: "#1f4f9c", water: "#3b82d6",
      parks: "#2a66b8", meadows: "#5b9be0", forest: "#143c78", border: "#0b2a5b"},
    terracotta: {label: "Terracotta", roads: "#3b2a22", buildings: "#b5532f", water: "#2f7f8f",
      parks: "#6f7f3a", meadows: "#a3a04a", forest: "#4d5a2a", border: "#3b2a22"},
    kueste: {label: "Coast", roads: "#2b3a42", buildings: "#7a8c96", water: "#0a8fc4",
      parks: "#3f9a7b", meadows: "#7fc4a8", forest: "#1f6f5c", border: "#2b3a42"},
    wueste: {label: "Desert", roads: "#4a3a28", buildings: "#a8683a", water: "#2e8aa8",
      parks: "#8a8a3a", meadows: "#c4a35a", forest: "#5c6b2a", border: "#4a3a28"},
    alpin: {label: "Alpine", roads: "#30363d", buildings: "#7b5e4b", water: "#3a7fb8",
      parks: "#3f7a3a", meadows: "#7aa65a", forest: "#1f4a2a", border: "#30363d"},
    smaragd: {label: "Emerald", roads: "#12332a", buildings: "#2f8f6a", water: "#1d6fa8",
      parks: "#1f9a5a", meadows: "#6fcf97", forest: "#0f5a3a", border: "#12332a"},
    mokka: {label: "Mocha", roads: "#2e1f16", buildings: "#7a4a2e", water: "#5a6f8a",
      parks: "#6a5a2e", meadows: "#a08a52", forest: "#4a3a1e", border: "#2e1f16"}
  };
  for (const theme of Object.values(themes)) {
    // Themes without their own symbol colours reuse their layer pens.
    theme["sym-verkehr"] ??= theme.water;
    theme["sym-kultur"] ??= theme.buildings;
    theme["sym-freizeit"] ??= theme.parks;
    theme["sym-gesundheit"] ??= theme.roads;
  }
  const roadClasses = [
    {id: "autobahn", label: "Motorway, expressway", types: ["motorway", "motorway_link", "trunk", "trunk_link"]},
    {id: "haupt", label: "Main road", types: ["primary", "primary_link"]},
    {id: "land", label: "Secondary road", types: ["secondary", "secondary_link"]},
    {id: "neben", label: "Minor road", types: ["tertiary", "tertiary_link", "unclassified"]},
    {id: "wohn", label: "Residential street, access road", types: ["residential", "living_street", "service", "road"]},
    {id: "fuss", label: "Footpaths and walkways", types: ["footway", "pedestrian", "steps", "path", "corridor"]},
    {id: "rad", label: "Cycle paths", types: ["cycleway"]},
    {id: "feld", label: "Tracks and forest paths", types: ["track", "bridleway"]}
  ];
  // Unknown highway values count as residential streets.
  const roadClassOf = tags => (roadClasses.find(item => item.types.includes(tags?.highway)) ?? roadClasses[4]).id;
  Object.assign(themes.osm, {"rail-tram": "#8a3fa8", "rail-bahn": "#4d4d4d", "road-autobahn": "#d9576f", "road-haupt": "#e8963a", "road-land": "#c4a800",
    "road-neben": "#6b625a", "road-wohn": "#8f8780", "road-fuss": "#c0605a", "road-rad": "#2f6fd0",
    "road-feld": "#8a6a3a"});
  for (const theme of Object.values(themes)) {
    for (const item of roadClasses) theme["road-" + item.id] ??= theme.roads;
    theme.landuse ??= theme.meadows;
    theme["rail-tram"] ??= theme.roads;
    theme["rail-bahn"] ??= theme.roads;
  }
  const colorSlots = [
    ["roads", "Roads (no classes)", 0.3], ["buildings", "Buildings", 0.25], ["water", "Water", 0.25],
    ["parks", "Parks", 0.25], ["meadows", "Meadows", 0.25], ["forest", "Forest", 0.25],
    ["landuse", "Additional land use", 0.25],
    ["border", "Border", 0.4],
    ["road-autobahn", "Roads · Motorway", 0.5], ["road-haupt", "Roads · Main road", 0.4],
    ["road-land", "Roads · Secondary road", 0.35], ["road-neben", "Roads · Minor road", 0.3],
    ["road-wohn", "Roads · Residential street", 0.25], ["road-fuss", "Roads · Footpaths", 0.2],
    ["road-rad", "Roads · Cycle paths", 0.2], ["road-feld", "Roads · Tracks", 0.2],
    ["rail-tram", "Rail · Tram", 0.25], ["rail-bahn", "Rail · Railway", 0.25],
    ["sym-verkehr", "Symbols: transport, water", 0.25], ["sym-kultur", "Symbols: culture", 0.25],
    ["sym-freizeit", "Symbols: leisure", 0.25], ["sym-gesundheit", "Symbols: health, education", 0.25]
  ];
  const colorIds = colorSlots.map(([id]) => id);

  // ---- Symbols: drawn from a few strokes, in a unit square (-1…1, y down) ----
  const circle = (cx, cy, r, n = 20) => Array.from({length: n + 1}, (_, i) =>
    [cx + r * Math.cos(2 * Math.PI * i / n), cy + r * Math.sin(2 * Math.PI * i / n)]);
  const rectangle = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]];
  const glyphs = {
    P: [[[-.4, .7], [-.4, -.7], [.15, -.7], [.4, -.45], [.4, -.2], [.15, .05], [-.4, .05]]],
    H: [[[-.4, -.7], [-.4, .7]], [[.4, -.7], [.4, .7]], [[-.4, 0], [.4, 0]]],
    T: [[[-.5, -.7], [.5, -.7]], [[0, -.7], [0, .7]]],
    B: [[[-.4, .7], [-.4, -.7], [.15, -.7], [.4, -.45], [.15, -.05], [-.4, -.05]],
      [[.15, -.05], [.45, .2], [.45, .45], [.15, .7], [-.4, .7]]],
    S: [[[.4, -.5], [.2, -.7], [-.25, -.7], [-.45, -.45], [-.25, -.15], [.25, .15], [.45, .4],
      [.25, .7], [-.2, .7], [-.4, .5]]],
    W: [[[-.6, -.7], [-.3, .7], [0, -.2], [.3, .7], [.6, -.7]]],
    C: [[[.45, -.45], [.25, -.7], [-.2, -.7], [-.45, -.4], [-.45, .4], [-.2, .7], [.25, .7], [.45, .45]]],
    i: [[[0, -.7], [0, -.55]], [[0, -.25], [0, .7]]]
  };
  const glyph = (letter, scale = 1, dx = 0, dy = 0) =>
    glyphs[letter].map(line => line.map(([x, y]) => [x * scale + dx, y * scale + dy]));
  const house = [[-.9, -.1], [0, -.7], [.9, -.1], [-.9, -.1]];
  const wave = y => Array.from({length: 13}, (_, i) =>
    [-.9 + 1.8 * i / 12, y + .22 * Math.sin(2 * Math.PI * i / 6)]);

  const symbolCategories = {
    verkehr: "Transport and water", kultur: "Culture and public buildings",
    freizeit: "Leisure and nature", gesundheit: "Health and education"
  };
  // minArea: skip mapped areas smaller than the symbol (private pools, tiny car parks).
  const symbolCatalog = [
    {id: "bahnhof", label: "Railway station, halt", cat: "verkehr",
      filters: [[["railway", "station"]], [["railway", "halt"]]],
      draw: () => [circle(0, 0, .9), [[-.9, 0], [.9, 0]]]},
    {id: "tram", label: "Tram stop", cat: "verkehr",
      filters: [[["railway", "tram_stop"]]], draw: () => [circle(0, 0, .95), ...glyph("T", .8)]},
    {id: "busbahnhof", label: "Bus station", cat: "verkehr",
      filters: [[["amenity", "bus_station"]]], draw: () => [circle(0, 0, .95), ...glyph("B", .8)]},
    {id: "parkplatz", label: "Car park", cat: "verkehr", minArea: true,
      filters: [[["amenity", "parking"], ["parking", "!underground"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), ...glyph("P", .9)]},
    {id: "schleuse", label: "Lock", cat: "verkehr",
      filters: [[["waterway", "lock_gate"]]], draw: () => [[[-.5, -.9], [-.5, .9]], [[.5, -.9], [.5, .9]]]},
    {id: "wehr", label: "Weir", cat: "verkehr",
      filters: [[["waterway", "weir"]]],
      draw: () => [[[-.9, 0], [.9, 0]], [[-.9, -.5], [-.45, .5], [0, -.5], [.45, .5], [.9, -.5]]]},
    {id: "schwimmbad", label: "Swimming pool", cat: "verkehr", minArea: true,
      filters: [[["leisure", "swimming_pool"], ["access", "!private"]], [["leisure", "water_park"]],
        [["leisure", "sports_centre"], ["sport", "swimming"]]],
      draw: () => [wave(-.4), wave(.4)]},
    {id: "wasserturm", label: "Water tower", cat: "verkehr",
      filters: [[["man_made", "water_tower"]]],
      draw: () => [circle(0, -.45, .45), [[-.15, -.05], [-.15, .9]], [[.15, -.05], [.15, .9]]]},
    {id: "kirche", label: "Church", cat: "kultur",
      filters: [[["amenity", "place_of_worship"], ["religion", "christian"]]],
      draw: () => [[[0, -1], [0, 1]], [[-.6, -.4], [.6, -.4]]]},
    {id: "museum", label: "Museum", cat: "kultur", filters: [[["tourism", "museum"]]],
      draw: () => [[[-.9, -.2], [0, -.9], [.9, -.2], [-.9, -.2]], [[-.6, -.2], [-.6, .7]],
        [[-.2, -.2], [-.2, .7]], [[.2, -.2], [.2, .7]], [[.6, -.2], [.6, .7]], [[-.9, .7], [.9, .7]]]},
    {id: "theater", label: "Theatre", cat: "kultur", filters: [[["amenity", "theatre"]]],
      draw: () => [circle(0, 0, .9), [[-.3, -.35], [-.3, -.15]], [[.3, -.35], [.3, -.15]],
        Array.from({length: 9}, (_, i) => {
          const a = (25 + 130 * i / 8) * Math.PI / 180;
          return [.5 * Math.cos(a), .05 + .45 * Math.sin(a)];
        })]},
    {id: "burg", label: "Castle, palace", cat: "kultur", filters: [[["historic", "castle"]]],
      draw: () => [[[-.6, .85], [-.6, -.85], [-.3, -.85], [-.3, -.5], [0, -.5], [0, -.85], [.3, -.85],
        [.3, -.5], [.6, -.5], [.6, .85], [-.6, .85]]]},
    {id: "aussichtsturm", label: "Lookout tower", cat: "kultur",
      filters: [[["man_made", "tower"], ["tower:type", "observation"]]],
      draw: () => [[[-.35, .9], [-.2, -.5], [.2, -.5], [.35, .9]],
        [[-.6, -.5], [.6, -.5], [.5, -.9], [-.5, -.9], [-.6, -.5]]]},
    {id: "touristinfo", label: "Tourist information", cat: "kultur",
      filters: [[["tourism", "information"], ["information", "office"]]],
      draw: () => [circle(0, 0, .95), ...glyph("i", .9)]},
    {id: "rathaus", label: "Town hall", cat: "kultur", filters: [[["amenity", "townhall"]]],
      draw: () => [house, rectangle(-.8, -.1, .8, .85), [[0, -.7], [0, -1]]]},
    {id: "wc", label: "Public toilet", cat: "kultur", filters: [[["amenity", "toilets"]]],
      draw: () => [...glyph("W", .5, -.5), ...glyph("C", .5, .5)]},
    {id: "aussichtspunkt", label: "Viewpoint", cat: "freizeit",
      filters: [[["tourism", "viewpoint"]]],
      draw: () => [[[0, -.95], [.95, 0], [0, .95], [-.95, 0], [0, -.95]], circle(0, 0, .3, 12)]},
    {id: "spielplatz", label: "Playground", cat: "freizeit", minArea: true,
      filters: [[["leisure", "playground"]]],
      draw: () => [[[-.8, .9], [0, -.9], [.8, .9]], [[-.3, -.1], [-.3, .5]], [[.3, -.1], [.3, .5]],
        [[-.4, .5], [.4, .5]]]},
    {id: "stadion", label: "Stadium", cat: "freizeit", filters: [[["leisure", "stadium"]]],
      draw: () => [Array.from({length: 25}, (_, i) => [.95 * Math.cos(Math.PI * i / 12), .62 * Math.sin(Math.PI * i / 12)]),
        Array.from({length: 25}, (_, i) => [.55 * Math.cos(Math.PI * i / 12), .3 * Math.sin(Math.PI * i / 12)])]},
    {id: "friedhof", label: "Cemetery", cat: "freizeit",
      filters: [[["landuse", "cemetery"]], [["amenity", "grave_yard"]]],
      draw: () => [[[0, -.9], [0, .9]], [[-.5, -.4], [.5, -.4]]]},
    {id: "schule", label: "School", cat: "gesundheit", filters: [[["amenity", "school"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), ...glyph("S", .85)]},
    {id: "universitaet", label: "College, university", cat: "gesundheit",
      filters: [[["amenity", "university"]], [["amenity", "college"]]],
      draw: () => [[[-.9, -.2], [0, -.7], [.9, -.2], [0, .3], [-.9, -.2]],
        [[-.5, .05], [-.5, .6], [0, .9], [.5, .6], [.5, .05]]]},
    {id: "krankenhaus", label: "Hospital", cat: "gesundheit", filters: [[["amenity", "hospital"]]],
      draw: () => [rectangle(-.9, -.9, .9, .9), [[0, -.55], [0, .55]], [[-.55, 0], [.55, 0]]]}
  ];

  // Forest symbols by leaf type: circle (broadleaved), triangle (needleleaved), circle with stem (mixed or unknown).
  const treeShapes = {
    broadleaved: () => [circle(0, 0, 1, 12)],
    needleleaved: () => [[[0, -1], [.85, .8], [-.85, .8], [0, -1]]],
    mixed: () => [circle(0, -.2, .8, 12), [[0, .6], [0, 1]]]
  };

  const layerStyles = {
    roads: {label: "Roads and paths", color: "#222222"},
    rail: {label: "Rails and tram", color: "#444444"},
    buildings: {label: "Buildings", color: "#8c5749"},
    water: {label: "Water", color: "#256db0"},
    parks: {label: "Parks and gardens", color: "#477840"},
    meadows: {label: "Meadows and open land", color: "#6a9a3c"},
    forest: {label: "Forest", color: "#2f5a2c"},
    landuse: {label: "Additional land use", color: "#8a7440"}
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

  function hatchPaths(rings, polygon, onPaper, spacing, angleDegrees = 45, blockers = [], stats = {}) {
    // Intersect parallel scan lines with all rings using the even-odd rule,
    // so inner rings (courtyards, islands) stay empty. The angle is the line
    // direction on paper, clockwise from horizontal (y points down); 45° is
    // the former fixed diagonal.
    const a = angleDegrees * Math.PI / 180;
    const c = Math.cos(a);
    const s = Math.sin(a);
    const rotate = ([x, y]) => [x * c + y * s, -x * s + y * c];
    const restore = (u, v) => [u * c - v * s, u * s + v * c];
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
          const [p, pv] = ring[i - 1];
          const [q, qv] = ring[i];
          if ((pv > v) !== (qv > v)) crossings.push(p + (q - p) * (v - pv) / (qv - pv));
        }
      }
      crossings.sort((x, y) => x - y);
      for (let i = 0; i + 1 < crossings.length; i += 2) {
        const start = restore(crossings[i], v);
        const end = restore(crossings[i + 1], v);
        const segment = clipSegment(start, end, polygon);
        if (!segment) continue;
        const {pieces, cut} = subtractBlockers(segment[0], segment[1], blockers);
        if (cut) stats.cut = (stats.cut || 0) + 1;
        for (const piece of pieces) {
          const [from, to] = piece.map(onPaper);
          if (from !== to) paths.push("M" + from + "L" + to);
        }
      }
    }
    return paths;
  }

  // Cut a polyline into dash pieces (centre line lengths), continuing around corners.
  function dashPolyline(points, dash, gap) {
    const pieces = [];
    let current = null;
    let drawing = true;
    let left = dash;
    for (let i = 1; i < points.length; i++) {
      const [ax, ay] = points[i - 1];
      const [bx, by] = points[i];
      const length = Math.hypot(bx - ax, by - ay);
      if (length === 0) continue;
      const ux = (bx - ax) / length;
      const uy = (by - ay) / length;
      if (drawing && !current) current = [[ax, ay]];
      let position = 0;
      while (position < length) {
        const step = Math.min(left, length - position);
        position += step;
        left -= step;
        const point = [ax + ux * position, ay + uy * position];
        if (drawing) current.push(point);
        if (left <= 1e-9) {
          if (drawing) {
            pieces.push(current);
            current = null;
            drawing = false;
            left = gap;
          } else {
            drawing = true;
            current = [point];
            left = dash;
          }
        }
      }
    }
    if (current && current.length > 1) pieces.push(current);
    return pieces;
  }

  const dashedRoadClasses = ["fuss", "rad"];

  // Parallel line at distance d (paper mm) to the left of the walking direction; mitred bends.
  function offsetPolyline(points, d) {
    const pts = points.filter((p, i) => i === 0 || Math.hypot(p[0] - points[i - 1][0], p[1] - points[i - 1][1]) > 1e-6);
    if (pts.length < 2) return pts;
    const normals = [];
    for (let i = 1; i < pts.length; i++) {
      const dx = pts[i][0] - pts[i - 1][0];
      const dy = pts[i][1] - pts[i - 1][1];
      const length = Math.hypot(dx, dy);
      normals.push([-dy / length, dx / length]);
    }
    return pts.map((p, i) => {
      const a = i > 0 ? normals[i - 1] : null;
      const b = i < normals.length ? normals[i] : null;
      if (!a || !b) {
        const n = a || b;
        return [p[0] + n[0] * d, p[1] + n[1] * d];
      }
      let mx = a[0] + b[0];
      let my = a[1] + b[1];
      const ml = Math.hypot(mx, my);
      if (ml < 1e-6) return [p[0] + a[0] * d, p[1] + a[1] * d];
      mx /= ml;
      my /= ml;
      const scale = 1 / Math.max(mx * a[0] + my * a[1], 0.5);
      return [p[0] + mx * d * scale, p[1] + my * d * scale];
    });
  }

  // A road as a strip: k parallel lines, at least 1.2 pen widths apart, spread over the width.
  function stripLines(points, width, pen) {
    const k = Math.floor(width / (1.2 * pen) + 1e-9) + 1;
    if (k < 2) return [points];
    return Array.from({length: k}, (_, i) => offsetPolyline(points, -width / 2 + i * width / (k - 1)));
  }

  // Short cross lines at an even distance along a line (railway sleepers).
  function crossTies(points, spacing, half) {
    const ties = [];
    let next = spacing / 2;
    let travelled = 0;
    for (let i = 1; i < points.length; i++) {
      const [ax, ay] = points[i - 1];
      const [bx, by] = points[i];
      const length = Math.hypot(bx - ax, by - ay);
      if (length === 0) continue;
      const ux = (bx - ax) / length;
      const uy = (by - ay) / length;
      while (next <= travelled + length) {
        const t = next - travelled;
        const x = ax + ux * t;
        const y = ay + uy * t;
        ties.push([[x + uy * half, y - ux * half], [x - uy * half, y + ux * half]]);
        next += spacing;
      }
      travelled += length;
    }
    return ties;
  }

  function pointInPolygon([x, y], polygon) {
    let inside = false;
    for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
      const [xi, yi] = polygon[i];
      const [xj, yj] = polygon[j];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inside = !inside;
    }
    return inside;
  }

  // Keep a symbol only when all four corners of its box lie inside the frame.
  function symbolFits([x, y], half, polygon) {
    return [[-1, -1], [1, -1], [1, 1], [-1, 1]].every(([dx, dy]) =>
      pointInPolygon([x + dx * half, y + dy * half], polygon));
  }

  function ringCentroid(points) {
    let area = 0;
    let cx = 0;
    let cy = 0;
    for (let i = 0; i < points.length - 1; i++) {
      const [x0, y0] = points[i];
      const [x1, y1] = points[i + 1];
      const cross = x0 * y1 - x1 * y0;
      area += cross;
      cx += (x0 + x1) * cross;
      cy += (y0 + y1) * cross;
    }
    if (Math.abs(area) < 1e-9) return null;
    return [cx / (3 * area), cy / (3 * area)];
  }

  function lineMidpoint(points) {
    let total = 0;
    for (let i = 1; i < points.length; i++) total += Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
    let walk = total / 2;
    for (let i = 1; i < points.length; i++) {
      const length = Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
      if (walk <= length && length > 0) {
        const t = walk / length;
        return [points[i - 1][0] + t * (points[i][0] - points[i - 1][0]),
          points[i - 1][1] + t * (points[i][1] - points[i - 1][1])];
      }
      walk -= length;
    }
    return points[0];
  }

  // Place point symbols for nodes and for the centres of mapped areas and lines.
  function symbolPaths(pois, enabled, size, geometry) {
    const {polygon, onPaper, project, widths = {}} = geometry;
    const half = size / 2;
    const placed = Object.fromEntries(enabled.map(id => [id, []]));
    const result = {};
    let count = 0;
    const candidates = [];
    for (const node of pois.nodes) candidates.push({tags: node.tags, at: project([node.lat, node.lon]), area: 0});
    for (const way of pois.ways) {
      const points = way.geometry.map(point => project(point));
      if (points.length < 2 || points.some(point => !point)) continue;
      const xs = points.map(point => point[0]);
      const ys = points.map(point => point[1]);
      const closed = points.length >= 4 && samePoint(way.geometry[0], way.geometry.at(-1));
      const at = closed ? ringCentroid(points) ?? lineMidpoint(points) : lineMidpoint(points);
      candidates.push({tags: way.tags, at,
        area: closed ? Math.min(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)) : 0});
    }
    for (const {tags, at, area} of candidates) {
      if (!tags || !at) continue;
      const symbol = symbolCatalog.find(item => enabled.includes(item.id) && matchFilters(tags, item.filters));
      if (!symbol) continue;
      if (symbol.minArea && area && area < size * 0.8) continue;
      if (!symbolFits(at, half + (widths["sym-" + symbol.cat] ?? 0) / 2, polygon)) continue;
      // The same place is often mapped as a point and as an area.
      if (placed[symbol.id].some(other => Math.hypot(other[0] - at[0], other[1] - at[1]) < size * 1.6)) continue;
      placed[symbol.id].push(at);
      const paths = symbol.draw().map(line =>
        "M" + line.map(([x, y]) => onPaper([at[0] + x * half, at[1] + y * half])).join("L"));
      (result[symbol.cat] ??= []).push(...paths);
      count += paths.length;
    }
    return {byCategory: result, count};
  }

  // Staggered grid of tree symbols inside an area; holes and the area's edge stay clear.
  function forestSymbolPaths(rings, polygon, onPaper, tags, spacing, size, width = 0) {
    const kind = tags?.leaf_type === "broadleaved" || tags?.leaf_type === "needleleaved"
      ? tags.leaf_type : "mixed";
    const half = size / 2;
    const shape = treeShapes[kind]();
    const all = rings.flat();
    const frame = polygon;
    const minX = Math.max(Math.min(...all.map(p => p[0])), Math.min(...frame.map(p => p[0])));
    const maxX = Math.min(Math.max(...all.map(p => p[0])), Math.max(...frame.map(p => p[0])));
    const minY = Math.max(Math.min(...all.map(p => p[1])), Math.min(...frame.map(p => p[1])));
    const maxY = Math.min(Math.max(...all.map(p => p[1])), Math.max(...frame.map(p => p[1])));
    const rowHeight = spacing * 0.866;
    const paths = [];
    const clearance = half * 1.15 + width / 2;
    for (let row = Math.ceil(minY / rowHeight); row * rowHeight <= maxY; row++) {
      const y = row * rowHeight;
      const shift = Math.abs(row % 2) * spacing / 2;
      for (let column = Math.ceil((minX - shift) / spacing); column * spacing + shift <= maxX; column++) {
        const point = [column * spacing + shift, y];
        let inside = false;
        for (const ring of rings) if (pointInPolygon(point, ring)) inside = !inside;
        if (!inside || !symbolFits(point, half + width / 2, frame)) continue;
        let near = false;
        for (const ring of rings) {
          for (let i = 1; i < ring.length && !near; i++) {
            const [ax, ay] = ring[i - 1];
            const [bx, by] = ring[i];
            const dx = bx - ax;
            const dy = by - ay;
            const length = dx * dx + dy * dy;
            const t = length ? Math.max(0, Math.min(1, ((point[0] - ax) * dx + (point[1] - ay) * dy) / length)) : 0;
            near = Math.hypot(point[0] - ax - t * dx, point[1] - ay - t * dy) < clearance;
          }
          if (near) break;
        }
        if (near) continue;
        for (const line of shape) {
          paths.push("M" + line.map(([x, z]) => onPaper([point[0] + x * half, point[1] + z * half])).join("L"));
        }
      }
    }
    return paths;
  }

  function layersToSvg(layers, geometry) {
    const {paperWidth, paperHeight, polygon, onPaper, project, drawBorder, hatch,
      bridgeBlockers: blockers = [], colors = {}, forest = {mode: "hatch"},
      symbols = {byCategory: {}, count: 0}, widths = {}, roadClassesOn = false, dash = {length: 1.6, gap: 1},
      roadStrip = {}, rail = {gauge: 1, tie: 2.2, tieLength: 1.6},
      simplify = {on: false, minLength: 3, dropService: false}} = geometry;
    const stats = {cut: 0, dashLines: 0, dashPieces: 0, stripLines: 0, railLines: 0, simplified: 0};
    let count = 0;
    const groups = [];
    const group = (id, label, color, paths, width = 0.2) =>
      '<g id="' + id + '" inkscape:groupmode="layer" inkscape:label="' + label + '">' +
      paths.map(d => '<path d="' + d + '" fill="none" stroke="' + color +
        '" stroke-width="' + width + '"/>').join("") + '</g>';

    for (const [id, {lines, areas}] of Object.entries(layers)) {
      const {label} = layerStyles[id];
      const color = colors[id] || layerStyles[id].color;
      if (id === "rail") {
        // Tram: two parallel lines. Railway: one line with sleepers.
        const byKind = {tram: [], bahn: []};
        for (const line of lines) {
          const points = line.map(project);
          if (!points.every(Boolean) || points.length < 2) continue;
          stats.railLines++;
          if (line.tags?.railway === "tram") {
            for (const side of [-1, 1]) byKind.tram.push(lineToPath(offsetPolyline(points, side * rail.gauge / 2), polygon, onPaper));
          } else {
            byKind.bahn.push(lineToPath(points, polygon, onPaper));
            for (const tie of crossTies(points, rail.tie, rail.tieLength / 2)) byKind.bahn.push(lineToPath(tie, polygon, onPaper));
          }
        }
        for (const [kind, text] of [["tram", "Tram"], ["bahn", "Railway"]]) {
          const kindPaths = byKind[kind].filter(Boolean);
          if (!kindPaths.length) continue;
          count += kindPaths.length;
          groups.push(group("rail-" + kind, "Rail · " + text,
            colors["rail-" + kind] || color, kindPaths, widths["rail-" + kind]));
        }
        continue;
      }
      // Simplify: drop service roads (optional) and short dead ends / loose pieces. A piece is a
      // dead end when one of its end points is used by no other road piece.
      let roadLines = lines;
      if (id === "roads" && simplify.on) {
        const keyOf = point => point[0].toFixed(7) + "," + point[1].toFixed(7);
        const uses = new Map();
        for (const line of lines) for (const key of new Set(line.map(keyOf))) uses.set(key, (uses.get(key) || 0) + 1);
        roadLines = lines.filter(line => {
          if (simplify.dropService && line.tags?.highway === "service") { stats.simplified++; return false; }
          if (line.length < 2 || !(simplify.minLength > 0)) return true;
          const pts = line.map(project);
          if (!pts.every(Boolean)) return true;
          let length = 0;
          for (let i = 1; i < pts.length; i++) length += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
          if (length >= simplify.minLength) return true;
          const openEnd = uses.get(keyOf(line[0])) === 1 || uses.get(keyOf(line.at(-1))) === 1;
          if (openEnd) { stats.simplified++; return false; }
          return true;
        });
      }
      const drawn = roadLines.flatMap(line => {
        const points = line.map(project);
        if (id === "roads") {
          const cls = roadClassOf(line.tags);
          if (dashedRoadClasses.includes(cls) && points.every(Boolean)) {
            const pieces = dashPolyline(points, dash.length, dash.gap);
            stats.dashLines++;
            stats.dashPieces += pieces.length;
            return pieces.map(piece => ({d: lineToPath(piece, polygon, onPaper), tags: line.tags}));
          }
          const stripWidth = roadStrip[cls] || 0;
          if (stripWidth > 0 && points.every(Boolean)) {
            const pen = widths[roadClassesOn ? "road-" + cls : "roads"] || 0.3;
            const parts = stripLines(points, stripWidth, pen);
            if (parts.length > 1) stats.stripLines++;
            return parts.map(part => ({d: lineToPath(part, polygon, onPaper), tags: line.tags}));
          }
        }
        return [{d: lineToPath(points, polygon, onPaper), tags: line.tags}];
      }).filter(item => item.d);
      const paths = drawn.map(item => item.d);
      for (const area of areas) {
        const rings = area.map(ring => ring.map(project));
        if (rings.some(ring => ring.some(point => !point))) continue;
        for (const ring of rings) {
          const outline = lineToPath(ring, polygon, onPaper);
          if (outline) paths.push(outline);
        }
        if (id === "forest" && forest.mode !== "hatch") {
          paths.push(...forestSymbolPaths(rings, polygon, onPaper, area.tags, forest.spacing, forest.size, widths.forest));
        }
        // Only area layers carry hatching; roads and centre lines stay lines.
        const setting = id === "forest" && forest.mode === "symbols" ? undefined : hatch[id];
        // Bridge decks interrupt the water hatching only.
        if (setting) paths.push(...hatchPaths(rings, polygon, onPaper, setting.spacing,
          setting.angle, id === "water" ? blockers : [], stats));
      }
      if (id === "roads" && roadClassesOn) {
        // One pen per road class, each with its own colour and line width.
        for (const item of roadClasses) {
          const classPaths = drawn.filter(line => roadClassOf(line.tags) === item.id).map(line => line.d);
          if (!classPaths.length) continue;
          count += classPaths.length;
          groups.push(group("roads-" + item.id, "Roads · " + item.label,
            colors["road-" + item.id] || color, classPaths, widths["road-" + item.id]));
        }
        continue;
      }
      count += paths.length;
      groups.push(group(id, label, color, paths, widths[id]));
    }
    for (const [cat, paths] of Object.entries(symbols.byCategory)) {
      groups.push(group("symbols-" + cat, "Symbols · " + symbolCategories[cat],
        colors["sym-" + cat] || "#222222", paths, widths["sym-" + cat]));
    }
    count += symbols.count;
    if (!count) return null;
    if (drawBorder) {
      groups.push(group("border", "Border", colors.border || "#222222",
        ["M" + polygon.map(onPaper).join("L") + "Z"], widths.border));
    }
    const svg = '<svg xmlns="http://www.w3.org/2000/svg"' +
      ' xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"' +
      ' width="' + paperWidth + 'mm" height="' + paperHeight + 'mm" viewBox="0 0 ' +
      paperWidth + ' ' + paperHeight + '">' +
      '<!-- © OpenStreetMap contributors · https://www.openstreetmap.org/copyright -->' +
      groups.join("") + '</svg>';
    return {svg, count, bridgeCuts: stats.cut, symbolCount: symbols.count, stats};
  }

  const landuseTypes = {
    allotments: [[["landuse", "allotments"]]],
    cemetery: [[["landuse", "cemetery"]], [["amenity", "grave_yard"]]],
    sports: [[["leisure", "pitch"]], [["leisure", "sports_centre"]], [["leisure", "playground"]]],
    farmland: [[["landuse", "farmland"]], [["landuse", "orchard"]], [["landuse", "vineyard"]], [["landuse", "farmyard"]]],
    industrial: [[["landuse", "industrial"]], [["landuse", "commercial"]], [["landuse", "retail"]]],
    residential: [[["landuse", "residential"]]],
    other: [[["landuse", "brownfield"]], [["landuse", "construction"]], [["landuse", "quarry"]]]
  };
  const layerFilters = {
    roads: [[["highway"], ["area", "!yes"]]],
    rail: [[["railway", "tram"], ["tunnel", "!yes"]], [["railway", "rail"], ["tunnel", "!yes"]],
      [["railway", "light_rail"], ["tunnel", "!yes"]], [["railway", "narrow_gauge"], ["tunnel", "!yes"]]],
    buildings: [[["building", "!no"]]],
    water: [[["natural", "water"]], [["waterway"]], [["landuse", "reservoir"]]],
    parks: [[["leisure", "park"]], [["leisure", "garden"]]],
    meadows: [
      [["landuse", "grass"]], [["landuse", "meadow"]], [["landuse", "village_green"]],
      [["landuse", "recreation_ground"]], [["natural", "grassland"]]
    ],
    forest: [[["natural", "wood"]], [["landuse", "forest"]]],
    // Additional land use: only the kinds ticked in the list are queried and drawn.
    get landuse() {
      return Object.entries(landuseTypes).filter(([id]) => control("lu-" + id).checked).flatMap(([, f]) => f);
    }
  };

  // A way tagged for several green layers is drawn once, in this priority order.
  const greenLayers = ["parks", "meadows", "forest", "landuse"];
  const areaLayers = ["buildings", "water", ...greenLayers];
  function greenOwner(tags) {
    return greenLayers.find(id => tagsMatch(tags, id));
  }

  function tagsMatch(tags, id) {
    return matchFilters(tags, layerFilters[id]);
  }

  function matchFilters(tags, filters) {
    return filters.some(filter => filter.every(([key, value]) => {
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
      const matching = selectedLayers.filter(id => id !== "roads" && id !== "rail" && tagsMatch(tags, id) &&
        (!greenLayers.includes(id) || greenOwner(tags) === id));
      if (!matching.length || members.some(member => !member.geometry ||
          member.geometry.length < 2 || member.geometry.some(point => !point))) continue;
      const outer = joinRings(members.filter(member => member.role !== "inner").map(m => m.geometry));
      const inner = joinRings(members.filter(member => member.role === "inner").map(m => m.geometry));
      if (!outer?.length || !inner) continue;
      for (const id of matching) {
        const rings = [...outer, ...inner];
        rings.tags = tags;
        layers[id].areas.push(rings);
        for (const member of members) assembledMembers[id].add(member.ref);
      }
    }
    for (const {id: wayId, tags, geometry} of ways) {
      if (!tags || !Array.isArray(geometry) || geometry.length < 2) continue;
      const closed = geometry.length >= 4 && geometry.every(Boolean) &&
        samePoint(geometry[0], geometry.at(-1));
      for (const id of selectedLayers) {
        if (assembledMembers[id].has(wayId) || !tagsMatch(tags, id)) continue;
        if (greenLayers.includes(id) && greenOwner(tags) !== id) continue;
        const area = closed && tags.area !== "no" &&
          (id === "buildings" || greenLayers.includes(id) ||
            (id === "water" && (tags.natural === "water" || tags.landuse === "reservoir" ||
              tags.waterway === "riverbank" || tags.area === "yes")));
        if (area) {
          const rings = [geometry];
          rings.tags = tags;
          layers[id].areas.push(rings);
        }
        else layers[id].lines.push(Object.assign(geometry.slice(), {tags}));
      }
    }
    return layers;
  }

  function bridgeWays(ways) {
    return ways.filter(way => way.tags?.bridge && way.tags.bridge !== "no" &&
      (way.tags.highway || way.tags.railway) && Array.isArray(way.geometry) &&
      way.geometry.length >= 2);
  }

  function parseLayers(text, selectedLayers) {
    if (text.trimStart().startsWith("<")) {
      const doc = new DOMParser().parseFromString(text, "text/xml");
      const osm = doc.documentElement;
      if (osm.localName !== "osm" || doc.querySelector("parsererror")) {
        throw new Error("Response is not an OSM map file.");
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
      const pointTags = Array.from(osm.querySelectorAll("node[id][lat][lon]"), node => ({
        tags: readTags(node), lat: Number(node.getAttribute("lat")), lon: Number(node.getAttribute("lon"))
      })).filter(node => Object.keys(node.tags).length);
      return {layers: selectLayers(ways, relations, selectedLayers), bridges: bridgeWays(ways),
        pois: {nodes: pointTags, ways: ways.filter(way => way.tags && way.geometry.length >= 2)}};
    }
    let data;
    try {
      data = JSON.parse(text);
    } catch {
      throw new Error("Response contains neither Overpass JSON nor OSM XML.");
    }
    if (data?.remark || !Array.isArray(data?.elements)) {
      throw new Error("Overpass did not return complete map data.");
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
    const pointTags = data.elements.filter(item => item?.type === "node" && item.tags &&
      Number.isFinite(item.lat) && Number.isFinite(item.lon))
      .map(item => ({tags: item.tags, lat: item.lat, lon: item.lon}));
    return {layers: selectLayers(ways, relations, selectedLayers), bridges: bridgeWays(ways),
      pois: {nodes: pointTags, ways: ways.filter(way => way.tags && way.geometry.length >= 2)}};
  }

  function overpassQuery(bounds, selectedLayers, withBridges, symbolIds = []) {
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
        (id === "roads" || id === "rail" ? "" : 'relation["type"="multipolygon"]' + tags + bbox);
    }));
    if (withBridges) {
      // Bridge decks are needed even when the road layer itself is off.
      const bbox = "(" + bounds.join(",") + ");";
      for (const kind of ["highway", "railway"]) {
        selectors.push("way[" + '"' + kind + '"]["bridge"]["bridge"!="no"]' + bbox);
      }
    }
    const bbox = "(" + bounds.join(",") + ");";
    for (const symbol of symbolCatalog.filter(item => symbolIds.includes(item.id))) {
      for (const filter of symbol.filters) {
        const tags = filter.map(([key, value]) => value.startsWith("!")
          ? '["' + key + '"!="' + value.slice(1) + '"]' : '["' + key + '"="' + value + '"]').join("");
        selectors.push("node" + tags + bbox + "way" + tags + bbox);
      }
    }
    return "[out:json][timeout:90];(" + selectors.join("") + ");out geom;";
  }

  function osmMapUrl([south, west, north, east]) {
    // Limit these queries to small excerpts on the main OSM API.
    if ((north - south) * (east - west) > 0.02) return null;
    return "https://api.openstreetmap.org/api/0.6/map?" +
      new URLSearchParams({bbox: [west, south, east, north].join(",")});
  }

  async function loadLayers(query, directUrl, selectedLayers, report) {
    // The query is sent in the request body: with many symbol filters it is too long for a URL.
    const body = new URLSearchParams({data: query}).toString();
    const post = {method: "POST", body, headers: {"Content-Type": "application/x-www-form-urlencoded"}};
    const servers = [
      ["Overpass", "https://overpass-api.de/api/interpreter", post, 100000],
      ["Private.coffee", "https://overpass.private.coffee/api/interpreter", post, 100000]
    ];
    if (directUrl) servers.unshift(["OpenStreetMap", directUrl, {}, 20000]);
    const errors = [];
    for (const [name, url, options, limit] of servers) {
      report("Loading map layers · " + name + " (up to " + Math.round(limit / 1000) + " s) …");
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), limit);
      try {
        const response = await fetch(url, {...options, signal: controller.signal});
        if (!response.ok) throw new Error("HTTP " + response.status);
        return parseLayers(await response.text(), selectedLayers);
      } catch (error) {
        const detail = controller.signal.aborted ? "Timeout" :
          error instanceof TypeError ? "Network request failed" : error.message;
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
      message.textContent = "Wait until the map and the selection frame have loaded.";
      return;
    }
    const selectedLayers = Object.keys(layerStyles).filter(id => control("layer-" + id).checked);
    const symbolSize = control("symbol-size").valueAsNumber;
    const enabledSymbols = control("layer-symbols").checked
      ? symbolCatalog.filter(item => control("sym-" + item.id).checked).map(item => item.id) : [];
    if (!selectedLayers.length && !enabledSymbols.length) {
      message.textContent = "Select at least one SVG layer or symbol.";
      return;
    }
    if (enabledSymbols.length && !(symbolSize >= 1)) {
      message.textContent = "Enter a symbol size of at least 1 mm.";
      return;
    }
    // One line width per pen colour: equal colours are the same pen and take the largest value.
    const rawPens = colorIds.map(id => ({id, color: control("color-" + id).value.toLowerCase(),
      width: control("width-" + id).valueAsNumber}));
    if (rawPens.some(pen => !(pen.width >= 0.05))) {
      message.textContent = "Enter a line width of at least 0.05 mm for every pen color.";
      return;
    }
    const widestByColor = {};
    for (const pen of rawPens) widestByColor[pen.color] = Math.max(widestByColor[pen.color] ?? 0, pen.width);
    const widths = Object.fromEntries(rawPens.map(pen => [pen.id, widestByColor[pen.color]]));
    const dash = {length: control("dash-length").valueAsNumber, gap: control("dash-gap").valueAsNumber};
    if (selectedLayers.includes("roads")) {
      const penWidth = Math.max(widths["road-fuss"], widths["road-rad"]);
      if (!(dash.length >= 0.3 && dash.gap >= 0.3)) {
        message.textContent = "Enter a dash length and gap of at least 0.3 mm for footpaths and cycle paths.";
        return;
      }
      if (dash.length < penWidth || dash.gap < penWidth * 1.2) {
        message.textContent = "Footpaths and cycle paths: dash length at least " + decimals.format(penWidth) +
          " mm and gap at least " + decimals.format(penWidth * 1.2) + " mm (line width " +
          decimals.format(penWidth) + " mm).";
        return;
      }
    }
    const simplify = {on: control("clean-roads").checked, minLength: control("clean-length").valueAsNumber,
      dropService: control("clean-service").checked};
    if (selectedLayers.includes("roads") && simplify.on && !(simplify.minLength >= 0)) {
      message.textContent = "Enter a value of 0 mm or more for the dead-end length.";
      return;
    }
    if (selectedLayers.includes("landuse") && !Object.keys(landuseTypes).some(id => control("lu-" + id).checked)) {
      message.textContent = "Select at least one kind for “Additional land use”.";
      return;
    }
    const roadStrip = {};
    if (control("road-fill").checked) {
      for (const id of ["autobahn", "haupt", "land", "neben", "wohn"]) {
        const value = control("rw-" + id).valueAsNumber;
        if (!(value >= 0)) {
          message.textContent = "Enter a carriageway width of at least 0 mm.";
          return;
        }
        roadStrip[id] = value;
      }
    }
    const rail = {gauge: control("rail-gauge").valueAsNumber, tie: control("rail-tie").valueAsNumber,
      tieLength: control("rail-tie-length").valueAsNumber};
    if (selectedLayers.includes("rail")) {
      const railWidth = Math.max(widths["rail-tram"], widths["rail-bahn"]);
      if (!(rail.gauge >= 0.3 && rail.tie >= 0.5 && rail.tieLength >= 0.4)) {
        message.textContent = "Enter a tram spacing of at least 0.3 mm, sleeper spacing of at least 0.5 mm and sleeper length of at least 0.4 mm.";
        return;
      }
      if (rail.gauge < railWidth * 1.2 || rail.tie < railWidth * 2.4) {
        message.textContent = "Rails: tram spacing at least " + decimals.format(railWidth * 1.2) +
          " mm and sleeper spacing at least " + decimals.format(railWidth * 2.4) + " mm (line width " +
          decimals.format(railWidth) + " mm).";
        return;
      }
    }
    const forest = {mode: control("forest-mode").value,
      spacing: control("forest-sym-spacing").valueAsNumber, size: control("forest-sym-size").valueAsNumber};
    if (selectedLayers.includes("forest") && forest.mode !== "hatch") {
      if (!(forest.spacing >= 1.5 && forest.size >= 0.8)) {
        message.textContent = "Forest: enter a symbol spacing of at least 1.5 mm and a symbol size of at least 0.8 mm.";
        return;
      }
      if (forest.spacing < forest.size + widths.forest) {
        message.textContent = "Forest: the symbol spacing must be at least symbol size plus line width (" +
          decimals.format(forest.size + widths.forest) + " mm), otherwise the trees touch.";
        return;
      }
    }
    const box = selection.bbox;
    const bounds = [box.getSouth(), box.getWest(), box.getNorth(), box.getEast()];
    if (bounds[1] < -180 || bounds[3] > 180) {
      message.textContent = "Export currently supports map sections between −180° and 180° longitude.";
      return;
    }
    // Each area layer has its own spacing and angle; only selected ones are checked.
    const hatch = {};
    for (const id of selectedLayers.filter(id => id !== "roads" && id !== "rail" &&
        !(id === "forest" && forest.mode === "symbols"))) {
      const spacingField = control("hatch-spacing-" + id);
      const angleField = control("hatch-angle-" + id);
      const spacing = spacingField.valueAsNumber;
      const angle = angleField.valueAsNumber;
      if (!Number.isFinite(spacing) || !spacingField.checkValidity()) {
        message.textContent = "Enter a hatch spacing of at least 0.1 mm for " + layerStyles[id].label + ".";
        return;
      }
      if (!Number.isFinite(angle)) {
        message.textContent = "Enter a hatch angle in degrees for " + layerStyles[id].label + ".";
        return;
      }
      // Lines must not merge: the centre-to-centre pitch needs at least 1.2 line widths.
      const gap = control("hatch-gap").checked;
      const pitch = gap ? spacing + widths[id] : spacing;
      if (pitch < widths[id] * 1.2) {
        message.textContent = layerStyles[id].label + ": the hatch spacing is too small for the line width " +
          decimals.format(widths[id]) + " mm (centre to centre at least " +
          decimals.format(widths[id] * 1.2) + " mm).";
        return;
      }
      hatch[id] = {spacing: pitch, angle};
    }
    const directUrl = osmMapUrl(bounds);
    const {paperWidth, paperHeight, shape, rotation} = format;
    const polygon = shapePolygon(shape, selection.widthMm, selection.heightMm);
    const center = map.project(selectionCenter, 0);
    const angle = rotation * Math.PI / 180;
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const scale = worldScale;
    const geometry = {
      paperWidth, paperHeight, polygon, hatch, forest, widths, dash, roadStrip, rail, simplify, roadClassesOn: control("road-classes").checked,
      drawBorder: control("draw-border").checked,
      colors: Object.fromEntries(colorIds.map(id => [id, control("color-" + id).value])),
      onPaper: ([x,y]) => (x + paperWidth / 2).toFixed(3) + " " + (y + paperHeight / 2).toFixed(3),
      project(coordinates) {
        if (!coordinates || !coordinates.every(Number.isFinite)) return null;
        const point = map.project(coordinates, 0);
        const x = (point.x - center.x) / scale;
        const y = (point.y - center.y) / scale;
        return [x * cos + y * sin, -x * sin + y * cos];
      }
    };
    // The deck cut-out only matters for the water hatching.
    const useBridges = selectedLayers.includes("water") && control("clear-bridges").checked;
    exportButton.disabled = true;
    try {
      const query = overpassQuery(bounds, selectedLayers, useBridges, enabledSymbols);
      const {layers, bridges, pois} = await loadLayers(query, directUrl, selectedLayers,
        text => { message.textContent = text; });
      geometry.symbols = enabledSymbols.length
        ? symbolPaths(pois, enabledSymbols, symbolSize, geometry) : {byCategory: {}, count: 0};
      geometry.bridgeBlockers = useBridges
        ? bridgeBlockers(bridges, geometry.project, 1000 / selection.ratio) : [];
      const result = layersToSvg(layers, geometry);
      if (!result) {
        message.textContent = "No lines found for the selected layers in the map section.";
        return;
      }
      downloadUrl = URL.createObjectURL(new Blob([result.svg], {type: "image/svg+xml"}));
      downloadLink.href = downloadUrl;
      downloadLink.hidden = false;
      svgText.value = result.svg;
      svgSource.hidden = false;
      message.textContent = result.count + " paths ready in the selected layers." +
        (result.symbolCount ? " " + result.symbolCount + " symbol strokes." : "") +
        (selectedLayers.includes("roads") ? " Footpaths/cycle paths: " + result.stats.dashLines +
          " lines split into " + result.stats.dashPieces + " dashes; carriageway strips: " +
          result.stats.stripLines + "." : "") +
        (selectedLayers.includes("roads") && simplify.on ? " Road network simplified: " + result.stats.simplified + " pieces removed." : "") +
        (result.stats.railLines ? " Rails: " + result.stats.railLines + " lines." : "") +
        (result.bridgeCuts ? " " + result.bridgeCuts + " hatch lines interrupted at bridges." : "");
    } catch (error) {
      message.textContent = "Export failed · " + error.message;
      message.scrollIntoView?.({block: "nearest"});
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

  // One checkbox per symbol, grouped by category.
  control("symbol-list").innerHTML = Object.entries(symbolCategories).map(([cat, name]) =>
    '<details><summary>' + name + '</summary>' + symbolCatalog.filter(item => item.cat === cat).map(item =>
      '<label><input type="checkbox" id="sym-' + item.id + '" checked> ' + item.label + '</label>').join("") +
    '</details>').join("");
  const hatchControls = ["buildings", "water", "parks", "meadows", "forest", "landuse"].flatMap(id =>
    ["hatch-spacing-" + id, "hatch-angle-" + id]);
  const formatControls = ["paper", "orientation", "width", "height", "shape", "rotation", "paper-margin",
    ...hatchControls, "forest-mode", "forest-sym-spacing", "forest-sym-size", "symbol-size", "dash-length", "dash-gap",
    "rw-autobahn", "rw-haupt", "rw-land", "rw-neben", "rw-wohn", "rail-gauge", "rail-tie", "rail-tie-length", "clean-length", "ui-mode"];
  const drawingControls = ["draw-border", "clean-roads", "clean-service", "clear-bridges", ...Object.keys(landuseTypes).map(id => "lu-" + id),
    ...Object.keys(layerStyles).map(id => "layer-" + id), "layer-symbols",
    ...symbolCatalog.map(item => "sym-" + item.id), "road-classes", "road-fill", "hatch-gap", "show-help"];
  const settingIds = [...formatControls, ...drawingControls, "theme",
    ...colorIds.map(id => "color-" + id), ...colorIds.map(id => "width-" + id)];

  function updateDrawingOptions() {
    control("border-preview").setAttribute("visibility",
      control("draw-border").checked ? "visible" : "hidden");
    saveView();
  }

  for (const id of formatControls) {
    // Settings saved before per-layer hatching had one shared spacing; it becomes
    // the starting value of every area layer. The angle starts at the old 45°.
    const legacy = id.startsWith("hatch-spacing-") ? view.settings?.["hatch-spacing"] : undefined;
    // Stand 21/22 had one green layer; its values start all three new ones.
    const green = ["parks", "meadows", "forest"].some(g => id.endsWith("-" + g))
      ? view.settings?.[id.replace(/-(parks|meadows|forest)$/, "-green")] : undefined;
    const saved = view.settings?.[id];
    if (typeof saved === "string") control(id).value = saved;
    else if (typeof green === "string") control(id).value = green;
    else if (typeof legacy === "string") control(id).value = legacy;
    control(id).addEventListener("input", updateFormat);
  }
  control("pen-colors").innerHTML = colorSlots.map(([id, label, width]) =>
    '<div class="pen"><span>' + label + '</span><input type="color" id="color-' + id +
    '" aria-label="Color ' + label + '"><input type="number" id="width-' + id +
    '" min="0.05" step="0.05" value="' + width + '" aria-label="Line width ' + label + ' in mm"></div>').join("");
  for (const [id] of colorSlots) {
    const savedWidth = view.settings?.["width-" + id];
    if (typeof savedWidth === "string" && savedWidth !== "") control("width-" + id).value = savedWidth;
    control("width-" + id).addEventListener("input", saveView);
  }
  // Theme list and colours. A saved theme restores its colours; colours edited by
  // hand are saved separately and shown as "Custom".
  control("theme").innerHTML = Object.entries(themes).map(([key, {label}]) =>
    '<option value="' + key + '">' + label + '</option>').join("") +
    '<option value="custom">Custom</option>';
  function applyTheme(key) {
    for (const id of colorIds) control("color-" + id).value = themes[key][id];
  }
  applyTheme("osm");
  control("theme").value = "osm";
  const savedTheme = view.settings?.theme;
  if (typeof savedTheme === "string" && (savedTheme in themes || savedTheme === "custom")) {
    control("theme").value = savedTheme;
    if (savedTheme in themes) applyTheme(savedTheme);
  }
  for (const id of colorIds) {
    const savedColor = view.settings?.["color-" + id];
    if (control("theme").value === "custom" && /^#[0-9a-f]{6}$/i.test(savedColor)) {
      control("color-" + id).value = savedColor;
    }
    control("color-" + id).addEventListener("input", () => {
      control("theme").value = "custom";
      syncGallery();
      saveView();
    });
  }
  // Gallery: a small plotter-style sample map per theme, drawn in that theme's pen colours.
  function themePreview(key) {
    const t = themes[key];
    const hatch = (name, color, angle = 45) => '<pattern id="tp-' + key + '-' + name +
      '" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(' + angle + ')">' +
      '<line x1="0" y1="0" x2="0" y2="2.6" stroke="' + color + '" stroke-width=".7"/></pattern>';
    const fill = name => 'url(#tp-' + key + '-' + name + ')';
    return '<svg viewBox="0 0 120 76" role="img" aria-hidden="true"><defs>' +
      hatch("parks", t.parks) + hatch("meadows", t.meadows, 135) + hatch("water", t.water) +
      hatch("buildings", t.buildings) + '</defs>' +
      '<rect x="6" y="6" width="42" height="26" fill="' + fill("parks") + '" stroke="' + t.parks + '" stroke-width=".8"/>' +
      '<rect x="52" y="6" width="30" height="16" fill="' + fill("meadows") + '" stroke="' + t.meadows + '" stroke-width=".8"/>' +
      [[92, 14], [104, 10], [100, 22], [112, 20]].map(([x, y]) =>
        '<circle cx="' + x + '" cy="' + y + '" r="4" fill="none" stroke="' + t.forest + '" stroke-width=".9"/>').join("") +
      '<path d="M0 54 C30 44 60 60 120 46 L120 58 C60 70 30 56 0 66 Z" fill="' + fill("water") +
        '" stroke="' + t.water + '" stroke-width=".8"/>' +
      [[8, 38, 14, 10], [26, 38, 12, 10], [42, 36, 16, 8]].map(([x, y, w, h]) =>
        '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill("buildings") +
        '" stroke="' + t.buildings + '" stroke-width=".8"/>').join("") +
      '<path d="M0 34 L120 34" stroke="' + t["road-haupt"] + '" stroke-width="2.4" fill="none"/>' +
      '<path d="M62 0 L62 76" stroke="' + t["road-neben"] + '" stroke-width="1.6" fill="none"/>' +
      '<path d="M84 34 L84 76" stroke="' + t["road-wohn"] + '" stroke-width="1" fill="none"/>' +
      '<path d="M66 38 L116 38" stroke="' + t["road-fuss"] + '" stroke-width=".9" stroke-dasharray="3 2" fill="none"/>' +
      '<path d="M0 72 L120 72 M0 74 L120 74" stroke="' + t["rail-tram"] + '" stroke-width=".7" fill="none"/>' +
      '</svg>';
  }
  const galleryEl = control("theme-gallery");
  galleryEl.innerHTML = Object.entries(themes).map(([key, {label}]) =>
    '<button type="button" data-theme="' + key + '" aria-pressed="false">' + themePreview(key) +
    '<span>' + label + '</span></button>').join("");
  function syncGallery() {
    for (const button of galleryEl.querySelectorAll("button")) {
      button.setAttribute("aria-pressed", String(button.dataset.theme === control("theme").value));
    }
  }
  galleryEl.addEventListener("click", event => {
    const button = event.target.closest("button[data-theme]");
    if (!button) return;
    control("theme").value = button.dataset.theme;
    control("theme").dispatchEvent(new Event("change"));
  });
  control("theme").addEventListener("change", () => {
    if (control("theme").value in themes) applyTheme(control("theme").value);
    syncGallery();
    saveView();
  });
  syncGallery();
  for (const id of drawingControls) {
    const savedFlag = view.settings?.[id];
    const oldGreen = /^layer-(parks|meadows|forest)$/.test(id) ? view.settings?.["layer-green"] : undefined;
    if (typeof savedFlag === "boolean") control(id).checked = savedFlag;
    else if (typeof oldGreen === "boolean") control(id).checked = oldGreen;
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
  updateFormat();
  updateDrawingOptions();
  // ---- Explanations for every field (shown under the field; can be switched off) ----
  const HELP = {
    "ui-mode": "Light or dark. “Automatic” follows your system setting. In dark mode only the background map is darkened; the export is not affected.",
    "show-help": "Shows or hides these explanations under the fields.",
    paper: "Paper size to plot on. “Card” is a small test format, A2 is the target for the city map.",
    orientation: "Landscape = wider than tall, portrait = taller than wide.",
    width: "Custom paper width in millimetres (only for “Custom”).",
    height: "Custom paper height in millimetres (only for “Custom”).",
    shape: "Shape of the map section on the paper. All lines are clipped to this shape.",
    rotation: "Rotates the map within the section (0–359°). The paper stays put, symbols stay upright.",
    bounds: "The map bounds of the frame as west, south, east, north. You can paste values and jump to them with “Move to bounds”.",
    copy: "Copies the current bounds of the frame into the field and to the clipboard.",
    paste: "Pastes bounds from the clipboard into the field.",
    move: "Moves the frame to the entered bounds. The scale stays the same.",
    fit: "Fits the frame to the currently visible map section.",
    show: "Jumps to the frame in the map in case you lost sight of it.",
    preset: "Ready-made scales. You can also change the scale by dragging the size handle of the frame.",
    "scale-from-map": "Calculates the scale from the map zoom, as the map is currently displayed.",
    "paper-margin": "White margin around the drawing in millimetres. Reduces the usable plot area, not the scale.",
    "draw-border": "Draws the edge of the chosen shape as its own “Border” layer.",
    "clean-roads": "Removes short dead-end roads and path pieces (shorter than the value below) that connect to the network at one end only. Saves plotting time.",
    "clean-length": "Length on paper in millimetres. Shorter dead ends and loose pieces are removed. 0 = remove nothing.",
    "clean-service": "Leaves out service roads, driveways and parking aisles (OSM: service) entirely.",
    "layer-landuse": "Extra areas from OSM as outline with hatching. Choose which kinds in the list below. No satellite data is used.",
    "lu-allotments": "Allotment gardens.",
    "lu-cemetery": "Cemeteries.",
    "lu-sports": "Sports pitches, sports centres and playgrounds.",
    "lu-farmland": "Farmland, orchards, vineyards and farmyards.",
    "lu-industrial": "Commercial, industrial and retail areas.",
    "lu-residential": "Residential areas as one large area. Quickly covers everything in cities.",
    "lu-other": "Brownfield, construction sites and quarries.",
    "clear-bridges": "Leaves the water hatching clear under bridges so the bridge stays free.",
    "layer-roads": "Roads and paths as lines or strips. Footpaths and cycle paths are dashed.",
    "layer-rail": "Railway tracks and tram. Tram is drawn as a double line, railway as a line with sleepers.",
    "layer-buildings": "Buildings as outline with hatching. Courtyards stay empty.",
    "layer-water": "Lakes, rivers and streams. Areas are hatched, river centre lines stay lines.",
    "layer-parks": "Parks and gardens as outline with hatching.",
    "layer-meadows": "Meadows and open land as outline with hatching.",
    "layer-forest": "Forest, optionally with tree symbols, hatching or both.",
    "layer-symbols": "Small symbols for churches, stations, car parks etc. You choose which ones in the list below.",
    "symbol-size": "Edge length of a symbol on the paper in millimetres. Identical symbols keep at least 1.6x that distance apart.",
    theme: "Pen color set. Clicking a card in the gallery sets all colors. Your own changes result in “Custom”.",
    "road-classes": "Each road class gets its own layer with its own pen color and line width. Off: all roads in one layer.",
    "dash-length": "Length of one dash for footpaths and cycle paths in millimetres.",
    "dash-gap": "Gap between two dashes for footpaths and cycle paths in millimetres.",
    "road-fill": "Draws roads as strips of parallel lines instead of a single centre line. Off: centre lines only.",
    "rw-autobahn": "Width of the road strip on the paper (distance between the outer lines). Not the pen width. 0 = centre line only.",
    "rw-haupt": "Width of the road strip on the paper (distance between the outer lines). Not the pen width. 0 = centre line only.",
    "rw-land": "Width of the road strip on the paper (distance between the outer lines). Not the pen width. 0 = centre line only.",
    "rw-neben": "Width of the road strip on the paper (distance between the outer lines). Not the pen width. 0 = centre line only.",
    "rw-wohn": "Width of the road strip on the paper (distance between the outer lines). Not the pen width. 0 = centre line only.",
    "rail-gauge": "Distance between the two lines that represent a tram, in millimetres.",
    "rail-tie": "Distance between the cross ticks (sleepers) on railway lines in millimetres.",
    "rail-tie-length": "Length of one cross tick (sleeper) in millimetres.",
    "hatch-gap": "Off: the hatch spacing is measured from line centre to line centre. On: it is the free gap, and the line width is added.",
    "forest-mode": "Tree symbols, hatching or both for forests.",
    "forest-sym-spacing": "Spacing of the tree symbols in forests in millimetres (at least symbol size plus line width).",
    "forest-sym-size": "Size of one tree symbol in millimetres.",
    "export-svg": "Only now loads the OSM data, computes everything and produces exactly one SVG with named layers."
  };
  for (const id of ["buildings", "water", "parks", "meadows", "forest", "landuse"]) {
    HELP["hatch-spacing-" + id] = "Spacing of the hatch lines in millimetres. It must be at least 1.2x the line width of the layer.";
    HELP["hatch-angle-" + id] = "Direction of the hatching on the paper, clockwise from horizontal. 45° is the diagonal.";
  }
  for (const [id, text] of Object.entries(HELP)) {
    const el = control(id);
    if (!el) continue;
    el.title = text;
    if (id === "export-svg") continue;  // the sticky export bar stays compact
    const note = document.createElement("small");
    note.className = "help";
    note.textContent = text;
    (el.closest("label") || el).after(note);
  }
  for (const el of document.querySelectorAll("#pen-colors .pen input")) {
    el.title = el.type === "color" ? "Pen color of this layer" : "Line width of this pen in millimetres. It is used in the spacing calculation.";
  }
  function applyView() {
    const mode = control("ui-mode").value;
    const dark = mode === "dark" || (mode === "auto" && matchMedia("(prefers-color-scheme: dark)").matches);
    document.documentElement.dataset.mode = dark ? "dark" : "light";
    control("controls").classList.toggle("nohelp", !control("show-help").checked);
  }
  control("ui-mode").addEventListener("change", () => { applyView(); saveView(); });
  control("show-help").addEventListener("change", () => { applyView(); saveView(); });
  matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", applyView);
  applyView();

}

if (typeof L === "undefined") {
  status.textContent = "The map library could not be loaded.";
} else {
  startMap();
}
</script>
</body>
</html>
"""


TEXTE = {
    "de": {
        "name": "Deutsch",
        "title": "Stadtkarte für den Stiftplotter",
        "caption": "Kartenzoom ändert die Ansicht. Ziehe die Griffe, um den Rahmen zu verschieben oder seine Größe zu ändern.",
        "stand": "App-Stand 33 · Kartenbasis v9",
        "karte": KARTE_DE,
    },
    "en": {
        "name": "English",
        "title": "City map for the pen plotter",
        "caption": "Zooming the map only changes the view. Drag the handles to move the frame or change its size.",
        "stand": "App version 33 · Map base v9",
        "karte": KARTE_EN,
    },
}


def main():
    start = st.query_params.get("lang", "de")
    if start not in TEXTE:
        start = "de"
    sprache = st.session_state.get("sprache", start)
    st.set_page_config(page_title=TEXTE[sprache]["title"], layout="wide")
    sprache = st.radio(
        "Sprache / Language", list(TEXTE), format_func=lambda key: TEXTE[key]["name"],
        horizontal=True, key="sprache", index=list(TEXTE).index(start),
    )
    st.query_params["lang"] = sprache
    text = TEXTE[sprache]
    st.title(text["title"])
    st.caption(text["caption"])
    st.caption(text["stand"])
    components.html(text["karte"], height=860, scrolling=False)


if __name__ == "__main__":
    main()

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
    <option value="">Aus Karte</option>
    <option value="5000">1:5.000</option><option value="10000">1:10.000</option>
    <option value="14286">1:14.286</option><option value="25000">1:25.000</option>
    <option value="50000">1:50.000</option>
  </select>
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

  function updateFrame() {
    const size = map.getSize();
    const angle = format.rotation * Math.PI / 180;
    const cos = Math.cos(angle);
    const sin = Math.sin(angle);
    const rotatedWidth = Math.abs(format.width * cos) + Math.abs(format.height * sin);
    const rotatedHeight = Math.abs(format.width * sin) + Math.abs(format.height * cos);
    const zoomFactor = 2 ** map.getZoom();
    if (!(worldScale > 0)) {
      worldScale = Math.min(size.x * 0.76 / rotatedWidth, size.y * 0.75 / rotatedHeight) /
        zoomFactor;
    }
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

    const project = (x, y) => map.containerPointToLatLng(
      center.add([x * cos - y * sin, x * sin + y * cos])
    );
    const w = squareShape ? side : width;
    const h = format.shape === "Hexagon" ? side * Math.sqrt(3) / 2 :
      squareShape ? side : height;
    const groundWidth = map.distance(project(-w / 2, 0), project(w / 2, 0));
    const groundHeight = map.distance(project(0, -h / 2), project(0, h / 2));
    const ratio = groundWidth * 1000 / (w / scale);
    const meters = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 0 });
    const outlinePoints = format.shape === "Kreis"
      ? Array.from({length: 72}, (_, i) => {
          const a = i * Math.PI / 36;
          return [w / 2 * Math.cos(a), h / 2 * Math.sin(a)];
        })
      : format.shape === "Hexagon"
        ? Array.from({length: 6}, (_, i) => {
            const a = i * Math.PI / 3;
            return [w / 2 * Math.cos(a), w / 2 * Math.sin(a)];
          })
        : [[-w/2, -h/2], [w/2, -h/2], [w/2, h/2], [-w/2, h/2]];
    const bbox = L.latLngBounds(outlinePoints.map(([x, y]) => project(x, y)));
    const factor = {Kreis: Math.PI / 4, Hexagon: 0.75,
      Abgerundet: 1 - (4 - Math.PI) * (side * 0.12) ** 2 / (w * h)}[format.shape] ?? 1;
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
    selection = {bbox, ratio, w, h};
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
    const widthMm = selection.w / (worldScale * 2 ** map.getZoom());
    const heightMm = selection.h / (worldScale * 2 ** map.getZoom());
    worldScale = Math.max(dx / widthMm, dy / heightMm) / margin;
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
        settings: Object.fromEntries(formatControls.map(id => [id, control(id).value]))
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
    Object.assign(format, {width, height, shape: control("shape").value,
      rotation: Number(control("rotation").value)});
    control("degrees").textContent = format.rotation + "°";
    control("plot-area").textContent = decimals.format(width) + " × " +
      decimals.format(height) + " mm";
    preset.value = "";
    commitSelection();
  }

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

  const formatControls = ["paper", "orientation", "width", "height", "shape", "rotation"];
  for (const id of formatControls) {
    if (typeof view.settings?.[id] === "string") control(id).value = view.settings[id];
    control(id).addEventListener("input", updateFormat);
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
    st.caption("Ziehe am mittleren Griff, um den Rahmen zu verschieben. Der äußere Griff ändert seine Größe.")
    components.html(KARTE, height=720, scrolling=True)


if __name__ == "__main__":
    main()


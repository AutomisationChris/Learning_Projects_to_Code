"""Start mit: python -m streamlit run plotter_stadtkarte.py"""

import json

import streamlit as st
import streamlit.components.v1 as components


FORMATE = {
    "Karte": (100, 150),
    "A5": (148, 210),
    "A4": (210, 297),
    "A3": (297, 420),
    "A2": (420, 594),
    "Benutzerdefiniert": None,
}

KARTE = """
<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<style>
body { margin: 0; font-family: system-ui, sans-serif; }
#canvas { position: relative; height: 515px; overflow: hidden; }
#map { position: absolute; inset: 0; background: #e8eee8; }
#controls { display: flex; flex-wrap: wrap; gap: 6px; padding: 8px 0; align-items: center; }
#controls input, #controls select, #controls button {
  font: inherit; padding: 5px 7px; border: 1px solid #aeb8b1; border-radius: 5px;
}
#bounds { flex: 1 1 220px; min-width: 100px; }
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
<div id="status">Karte wird geladen …</div>
</div>
<div id="controls">
  <input id="bounds" placeholder="West, Süd, Ost, Nord" aria-label="Kartengrenzen">
  <button id="copy">Grenzen kopieren</button>
  <button id="paste">Grenzen einfügen</button>
  <button id="move" title="Auf eingegebene Grenzen zentrieren, Zoom beibehalten">Zu Grenzen verschieben</button>
  <button id="fit">Sichtbare Karte einpassen</button>
  <label for="preset">Maßstab</label>
  <select id="preset">
    <option value="">Aus Karte</option>
    <option value="5000">1:5.000</option><option value="10000">1:10.000</option>
    <option value="14286">1:14.286</option><option value="25000">1:25.000</option>
    <option value="50000">1:50.000</option>
  </select>
</div>
<p id="notice" role="status"></p>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
const format = __FORMAT__;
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
    const scale = Math.min(size.x * 0.76 / rotatedWidth, size.y * 0.75 / rotatedHeight);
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
    const center = size.divideBy(2);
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
    const coord = map.getCenter();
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
    const zoom = Math.log2(margin * Math.min(selection.w / dx, selection.h / dy));
    const center = corners[0].add(corners[2]).divideBy(2);
    map.setView(map.unproject(center, 0), zoom);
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
      notice.textContent = "Kartengrenzen eingepasst.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };

  document.getElementById("move").onclick = () => {
    try {
      map.panTo(parseBounds(boundsInput.value).getCenter());
      notice.textContent = "Ausschnitt auf die eingegebenen Grenzen zentriert.";
    } catch (error) {
      notice.textContent = error.message;
    }
  };

  document.getElementById("fit").onclick = () => {
    fitInFrame(map.getBounds());
    notice.textContent = "Die bisher sichtbare Karte liegt jetzt im Auswahlrahmen.";
  };

  preset.onchange = () => {
    if (!preset.value) return;
    const zoom = map.getZoom() + Math.log2(selection.ratio / Number(preset.value));
    map.setZoom(zoom);
  };

  tiles.on("loading", () => { tileError = false; });
  tiles.on("tileerror", () => { tileError = true; updateFrame(); });
  map.on("zoomend", () => { preset.value = ""; });
  map.on("moveend zoomend", () => {
    const center = map.getCenter();
    try {
      localStorage.setItem(viewKey, JSON.stringify({
        center: [center.lat, center.lng], zoom: map.getZoom()
      }));
    } catch {
      // Das Format bleibt unabhängig vom Kartenspeicher einstellbar.
    }
    updateFrame();
  });
  new ResizeObserver(() => {
    map.invalidateSize({ pan: false });
    updateFrame();
  }).observe(document.getElementById("map"));
  updateFrame();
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


def format_mm(value):
    return f"{value:g}".replace(".", ",")


def main():
    st.set_page_config(page_title="Stadtkarte für den Stiftplotter", layout="wide")
    with st.sidebar:
        st.header("Plotformat")
        papier = st.selectbox("Format", list(FORMATE))
        if papier == "Benutzerdefiniert":
            breite = st.number_input("Breite (mm)", min_value=1.0, value=150.0)
            hoehe = st.number_input("Höhe (mm)", min_value=1.0, value=100.0)
        else:
            breite, hoehe = FORMATE[papier]
            ausrichtung = st.radio("Ausrichtung", ["Querformat", "Hochformat"])
            if ausrichtung == "Querformat":
                breite, hoehe = hoehe, breite
        form = st.selectbox("Form", ["Rechteck", "Abgerundet", "Kreis", "Quadrat", "Hexagon"])
        drehung = st.slider("Kartendrehung (°)", 0, 359, 0,
                            help="Dreht den Auswahlrahmen im Uhrzeigersinn gegen Norden.")
        st.metric("Benötigte Plotfläche", f"{format_mm(breite)} × {format_mm(hoehe)} mm")
        st.caption("Breite × Höhe · Vergleiche die Maße mit deinem nutzbaren Verfahrbereich.")
        if form in ("Kreis", "Quadrat", "Hexagon"):
            st.caption("Die Form sitzt mittig im Format. Die kürzere Seite begrenzt ihre Größe.")

    st.title("Stadtkarte für den Stiftplotter")
    st.caption("Verschiebe und zoome die Karte, bis dein Motiv im orangefarbenen Rahmen liegt.")
    format_json = json.dumps({"width": breite, "height": hoehe, "shape": form, "rotation": drehung})
    components.html(KARTE.replace("__FORMAT__", format_json), height=650)


if __name__ == "__main__":
    main()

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
#map { position: absolute; inset: 0; background: #e8eee8; }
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

  const map = L.map("map").setView(view.center, view.zoom);
  const tiles = L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
  }).addTo(map);
  let tileError = false;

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
    status.textContent = tileError ? "Kartenkacheln konnten nicht vollständig geladen werden." :
      "Ausschnitt ca. " + meters.format(groundWidth) + " × " +
      meters.format(groundHeight) + " m · Maßstab ca. 1:" + meters.format(ratio);
  }

  tiles.on("loading", () => { tileError = false; });
  tiles.on("tileerror", () => { tileError = true; updateFrame(); });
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
    components.html(KARTE.replace("__FORMAT__", format_json), height=620)


if __name__ == "__main__":
    main()

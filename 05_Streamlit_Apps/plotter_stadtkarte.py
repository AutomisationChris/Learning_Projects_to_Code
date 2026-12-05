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
#frame {
  position: absolute; left: 50%; top: 50%;
  transform: translate(-50%, -50%);
  border: 2px solid #ee7832; box-sizing: border-box;
  box-shadow: 0 0 0 160vmax #14251b55;
  pointer-events: none; z-index: 450;
}
#status {
  position: absolute; left: 12px; bottom: 28px; z-index: 500;
  background: #fff; color: #17241d; padding: 7px 10px; border-radius: 6px;
  font-size: 13px; pointer-events: none;
}
</style>
</head>
<body>
<div id="map" aria-label="Karte zur Auswahl des Motivs"></div>
<div id="frame" aria-hidden="true"></div>
<div id="status">Karte wird geladen …</div>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
const format = __FORMAT__;
const status = document.getElementById("status");
const frame = document.getElementById("frame");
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
    const scale = Math.min(size.x * 0.76 / format.width, size.y * 0.75 / format.height);
    const width = format.width * scale;
    const height = format.height * scale;
    frame.style.width = width + "px";
    frame.style.height = height + "px";

    const center = size.divideBy(2);
    const west = map.containerPointToLatLng(center.subtract([width / 2, 0]));
    const east = map.containerPointToLatLng(center.add([width / 2, 0]));
    const north = map.containerPointToLatLng(center.subtract([0, height / 2]));
    const south = map.containerPointToLatLng(center.add([0, height / 2]));
    const meters = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 0 });
    status.textContent = tileError ? "Kartenkacheln konnten nicht vollständig geladen werden." :
      "Kartenausschnitt ca. " + meters.format(map.distance(west, east)) + " × " +
      meters.format(map.distance(north, south)) + " m";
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
        st.metric("Benötigte Plotfläche", f"{format_mm(breite)} × {format_mm(hoehe)} mm")
        st.caption("Breite × Höhe · Vergleiche die Maße mit deinem nutzbaren Verfahrbereich.")

    st.title("Stadtkarte für den Stiftplotter")
    st.caption("Verschiebe und zoome die Karte, bis dein Motiv im orangefarbenen Rahmen liegt.")
    format_json = json.dumps({"width": breite, "height": hoehe})
    components.html(KARTE.replace("__FORMAT__", format_json), height=620)


if __name__ == "__main__":
    main()

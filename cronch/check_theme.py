"""Check the bundled layout, navigation and read-only Cronch pages."""
from pathlib import Path
from xml.etree import ElementTree as ET
import struct

ROOT = Path(__file__).resolve().parents[1] / "gui/theme/portrait_hdpi"
def read(path):
    return ET.parse(ROOT / path).getroot()
ui = read("ui.xml")
assert any(x.get("name") == "/twres/pages/cronch.xml" for x in ui.findall("include/xml"))
cronch = read("pages/cronch.xml")
pages = {p.attrib["name"]: p for p in cronch.findall("pages/page")}
assert set(pages) == {"cronch_hub", "cronch_live_log", "cronch_rescue", "cronch_coop"}
actions = cronch.findall(".//action[@function]")
assert actions and all(a.attrib["function"] == "page" for a in actions), "Cronch pages must not invoke operational actions"
assert {a.text for a in actions} <= set(pages) | {"advanced"}
assert pages["cronch_live_log"].find("console") is not None
assert "%tw_active_slot%" in "".join(pages["cronch_rescue"].itertext())
assert "not verified" in "".join(pages["cronch_rescue"].itertext())
assert "CRONCH" in "".join(read("pages/templates/statusbar.xml").itertext())
assert any(x.text == "cronch_hub" for x in read("pages/advanced.xml").findall(".//action[@function='page']"))
assert "%fox_actual_build%" in "".join(read("pages/settings.xml").itertext())
image = next(x for x in read("resources/images.xml").findall("resources/image") if x.get("name") == "cronch_chicken")
png = (ROOT / "images" / (image.get("filename") + ".png")).read_bytes()
assert png[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", png[16:24]) == (42, 42)
print("Cronch UI integration checks passed")

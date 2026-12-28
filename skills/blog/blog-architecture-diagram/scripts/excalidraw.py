"""Helpers to generate an article architecture diagram as an .excalidraw file.

Usage: see the blog-architecture-diagram skill. Standard library only.
"""

import base64
import json
import mimetypes
import random
from pathlib import Path

BLUE, GREEN, YELLOW, VIOLET, RED, GREY = "#a5d8ff", "#b2f2bb", "#ffec99", "#d0bfff", "#ffc9c9", "#e9ecef"
FONT = 5  # Excalifont
LINE_HEIGHT = 1.25
GAP = 6
BOX_SIZE, LABEL_SIZE, TITLE_SIZE = 24, 22, 28
ARTICLE_WIDTH = 680  # width of a Medium image column, in px
MIN_READABLE = 11  # smallest text size a reader sees without zooming, in px


class Diagram:
    def __init__(self, seed: int = 42) -> None:
        self._random = random.Random(seed)
        self.elements: list[dict] = []
        self.files: dict[str, dict] = {}
        self._boxes: dict[str, tuple[float, float, float, float]] = {}

    def _base(self, kind: str, eid: str, x: float, y: float, w: float, h: float, **extra) -> dict:
        element = {
            "id": eid, "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0,
            "strokeColor": "#1e1e1e", "backgroundColor": "transparent", "fillStyle": "solid",
            "strokeWidth": 2, "strokeStyle": "solid", "roughness": 1, "opacity": 100,
            "groupIds": [], "frameId": None, "roundness": None,
            "seed": self._random.randint(1, 2**31), "version": 1,
            "versionNonce": self._random.randint(1, 2**31), "isDeleted": False,
            "boundElements": [], "updated": 1766300000000, "link": None, "locked": False,
        }
        element.update(extra)
        return element

    def _find(self, eid: str) -> dict:
        return next(e for e in self.elements if e["id"] == eid)

    def text(self, eid: str, x: float, y: float, content: str, size: int = 18,
             container: str | None = None, align: str = "center", color: str = "#1e1e1e") -> dict:
        lines = content.split("\n")
        element = self._base(
            "text", eid, x, y, max(len(line) for line in lines) * size * 0.55,
            len(lines) * size * LINE_HEIGHT,
            strokeColor=color, text=content, originalText=content, fontSize=size,
            fontFamily=FONT, textAlign=align, verticalAlign="middle" if container else "top",
            containerId=container, lineHeight=LINE_HEIGHT, autoResize=True,
            baseline=int(size * 0.9),
        )
        self.elements.append(element)
        return element

    def zone(self, eid: str, x: float, y: float, w: float, h: float, title: str, color: str) -> None:
        self.elements.append(self._base("rectangle", eid, x, y, w, h, strokeColor=color,
                                        strokeStyle="dashed", strokeWidth=1, roundness={"type": 3}))
        self.text(f"{eid}-title", x + 20, y + 14, title, size=TITLE_SIZE, align="left", color=color)

    def box(self, eid: str, x: float, y: float, w: float, h: float, label: str, bg: str,
            size: int = BOX_SIZE) -> None:
        rect = self._base("rectangle", eid, x, y, w, h, backgroundColor=bg, roundness={"type": 3})
        self.elements.append(rect)
        label_el = self.text(f"{eid}-label", x, y, label, size=size, container=eid)
        label_el["x"] = x + (w - label_el["width"]) / 2
        label_el["y"] = y + (h - label_el["height"]) / 2
        rect["boundElements"].append({"id": label_el["id"], "type": "text"})
        self._boxes[eid] = (x, y, w, h)

    def _anchor(self, eid: str, side: str) -> tuple[float, float]:
        x, y, w, h = self._boxes[eid]
        point = {"right": (x + w, y + h / 2), "left": (x, y + h / 2),
                 "top": (x + w / 2, y), "bottom": (x + w / 2, y + h)}[side]
        offset = {"right": (GAP, 0), "left": (-GAP, 0), "top": (0, -GAP), "bottom": (0, GAP)}[side]
        return point[0] + offset[0], point[1] + offset[1]

    def arrow(self, eid: str, src: str, src_side: str, dst: str, dst_side: str, label: str = "",
              dashed: bool = False, color: str = "#1e1e1e") -> None:
        sx, sy = self._anchor(src, src_side)
        ex, ey = self._anchor(dst, dst_side)
        element = self._base(
            "arrow", eid, sx, sy, abs(ex - sx), abs(ey - sy), strokeColor=color,
            strokeStyle="dashed" if dashed else "solid", roundness={"type": 2},
            points=[[0, 0], [ex - sx, ey - sy]], lastCommittedPoint=None,
            startBinding={"elementId": src, "focus": 0, "gap": GAP},
            endBinding={"elementId": dst, "focus": 0, "gap": GAP},
            startArrowhead=None, endArrowhead="arrow", elbowed=False,
        )
        self.elements.append(element)
        for target in (src, dst):
            self._find(target)["boundElements"].append({"id": eid, "type": "arrow"})
        if label:
            label_el = self.text(f"{eid}-label", 0, 0, label, size=LABEL_SIZE, container=eid, color=color)
            label_el["x"] = (sx + ex) / 2 - label_el["width"] / 2
            label_el["y"] = (sy + ey) / 2 - label_el["height"] / 2
            element["boundElements"].append({"id": label_el["id"], "type": "text"})

    def logo(self, name: str, source: str, file_id_prefix: str | None,
             x: float, y: float, w: float, h: float) -> None:
        """Embed an image from another .excalidraw (by file id prefix) or from a PNG/SVG path."""
        path = Path(source)
        if path.suffix == ".excalidraw":
            files = json.loads(path.read_text(encoding="utf-8"))["files"]
            fid = next(k for k in files if k.startswith(file_id_prefix or ""))
            self.files[fid] = files[fid]
        else:
            mime = mimetypes.guess_type(path.name)[0] or "image/png"
            fid = f"logo-{name}"
            data = base64.b64encode(path.read_bytes()).decode()
            self.files[fid] = {"mimeType": mime, "id": fid, "created": 1766300000000,
                               "dataURL": f"data:{mime};base64,{data}"}
        self.elements.append(self._base("image", f"logo-{name}", x, y, w, h,
                                        strokeColor="transparent", fileId=fid, status="saved",
                                        scale=[1, 1], crop=None))

    def readability(self) -> tuple[float, float]:
        """Canvas width, and the smallest text size once the image is shown ARTICLE_WIDTH px wide."""
        left = min(e["x"] for e in self.elements)
        right = max(e["x"] + e["width"] for e in self.elements)
        width = right - left
        smallest = min(e["fontSize"] for e in self.elements if e["type"] == "text")
        return width, smallest * min(1.0, ARTICLE_WIDTH / width)

    def save(self, path: str) -> None:
        width, shown = self.readability()
        if shown < MIN_READABLE:
            print(f"WARNING: canvas {width:.0f} px wide: the smallest text shows at {shown:.1f} px in an article "
                  f"(< {MIN_READABLE}). Narrow the canvas or enlarge the text.")
        document = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
                    "elements": self.elements,
                    "appState": {"gridSize": 20, "viewBackgroundColor": "#ffffff"},
                    "files": self.files}
        Path(path).write_text(json.dumps(document, indent=2), encoding="utf-8")
        print(f"{len(self.elements)} elements, {len(self.files)} files, canvas {width:.0f} px, "
              f"smallest text {shown:.1f} px in an article -> {path}")

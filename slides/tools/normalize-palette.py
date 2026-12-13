"""Apply the corporate design of Hochschule Fulda to all generated SVG diagrams.

Text and ink black, light grey for panels, green unchanged, Nunito Sans with Arial as fallback.
"""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ET.register_namespace('', 'http://www.w3.org/2000/svg')
INK, MUTED, LINE = '#000000', '#000000', '#888888'
BORDER, GRID, PANEL, WHITE = '#cccccc', '#dddddd', '#f4f1f2', '#ffffff'
GREEN = '#72bf44'
FONT = 'Nunito Sans, Arial, sans-serif'
# The graphic colours of the corporate design stay as they are.
KEEP = {(244, 241, 242), (110, 178, 247), (255, 166, 75), (255, 122, 215)}
# A surviving path is a positive statement and turns green. A failure mark is drawn in black.
MAP = {'#26776c': GREEN, '#9e4337': INK}

def rgb(value):
    if value == 'white': return (255, 255, 255)
    if value == 'black': return (0, 0, 0)
    if not value.startswith('#'): return None
    value = value[1:]
    if len(value) == 3: value = ''.join(c * 2 for c in value)
    if len(value) != 6: return None
    return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))

for file in sorted((ROOT / 'assets/diagrams').glob('*.svg')):
    tree = ET.parse(file)
    for element in tree.iter():
        tag = element.tag.split('}')[-1]
        if element.get('font-family'):
            element.set('font-family', FONT)
        for prop in ('fill', 'stroke'):
            value = element.get(prop)
            if value is None: continue
            color = rgb(value)
            if color is None: continue
            if color == (114, 191, 68):
                element.set(prop, GREEN)
                continue
            if color in KEEP:
                continue
            if value.lower() in MAP:
                element.set(prop, MAP[value.lower()])
                continue
            assert max(color) - min(color) < 24, (file.name, value)
            gray = round(sum(color) / 3)
            if tag == 'text':
                normalized = INK if gray < 80 else MUTED
            elif prop == 'stroke':
                if tag in ('rect', 'circle', 'ellipse'):
                    normalized = INK if gray < 80 else BORDER
                else:
                    normalized = INK if gray < 80 else GRID if gray >= 200 else LINE
            else:
                normalized = (WHITE if gray == 255 else PANEL if gray >= 230 else
                              GRID if gray >= 180 else INK if gray < 80 else LINE)
            element.set(prop, normalized)
    tree.write(file, encoding='unicode')
print('Unified palette applied to all diagrams.')

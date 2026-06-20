import re
from collections import Counter

class ColorExtractor:
    def extract(self, file_path: str) -> list:
        content = open(file_path).read()
        # Match hex colors
        hex_colors = re.findall(r"#[0-9a-fA-F]{3,8}", content)
        # Match rgb/rgba
        rgb_colors = re.findall(r"rgb[a]?\([^)]+\)", content)
        # Match named colors in fill/stroke attributes
        named = re.findall(r'(?:fill|stroke)="([a-zA-Z]+)"', content)
        named = [n for n in named if n not in ("none", "inherit", "currentColor")]

        all_colors = hex_colors + rgb_colors + named
        return Counter(all_colors).most_common()

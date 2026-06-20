from pathlib import Path

class SVGMerger:
    def merge(self, files: list) -> str:
        contents = []
        for f in files:
            svg = Path(f).read_text().strip()
            # Extract inner content (between <svg> tags)
            import re
            inner = re.sub(r"<svg[^>]*>", "", svg)
            inner = re.sub(r"</svg>", "", inner).strip()
            contents.append(inner)

        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100">
  {"".join(contents)}
</svg>"""

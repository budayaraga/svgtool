import re

class SVGValidator:
    def validate(self, file_path: str) -> dict:
        content = open(file_path).read()
        # Check SVG tag
        if not re.search(r"<svg[^>]*>", content):
            return {"valid": False, "error": "No <svg> root element found"}
        # Check closing tag
        if "</svg>" not in content:
            return {"valid": False, "error": "Missing </svg> closing tag"}
        # Check xmlns
        if "xmlns=" not in content:
            return {"valid": False, "error": "Missing xmlns attribute"}
        # Count elements
        elements = len(re.findall(r"<[a-zA-Z]+", content))
        return {"valid": True, "elements": elements}

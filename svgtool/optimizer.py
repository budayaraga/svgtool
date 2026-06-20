import re

class SVGOptimizer:
    def optimize(self, file_path: str) -> str:
        content = open(file_path).read()
        # Remove comments
        content = re.sub(r"<!--.*?-->", "", content, flags=re.DOTALL)
        # Remove metadata
        content = re.sub(r"<metadata>.*?</metadata>", "", content, flags=re.DOTALL)
        # Remove editor namespaces
        content = re.sub(r"\s*xmlns:(inkscape|sodipodi|sketch|rdf|dc|cc)="[^"]*"", "", content)
        # Remove empty groups
        content = re.sub(r"<g>\s*</g>", "", content)
        # Collapse whitespace
        content = re.sub(r"\s+", " ", content)
        content = re.sub(r"> <", "><", content)
        return content.strip()

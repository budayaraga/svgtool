class SVGGenerator:
    def generate(self, template: str, name: str = "default", size: int = 24) -> str:
        templates = {
            "icon": self._icon,
            "circle": self._circle,
            "rect": self._rect,
            "pattern": self._pattern,
        }
        return templates[template](name, size)

    def _icon(self, name, size):
        icons = {
            "star": f'<polygon points="{size//2},2 {size*0.62},{size*0.38} {size-2},{size*0.38} {size*0.68},{size*0.62} {size*0.8},{size-2} {size//2},{size*0.75} {size*0.2},{size-2} {size*0.32},{size*0.62} 2,{size*0.38} {size*0.38},{size*0.38}" fill="#333"/>',
            "heart": f'<path d="M{size//2} {size*0.85} C{size*0.2} {size*0.6} 0 {size*0.35} 0 {size*0.2} 0 {size*0.05} {size*0.2} 0 {size//2} {size*0.3} {size*0.8} 0 {size} {size*0.05} {size} {size*0.2} {size} {size*0.35} {size*0.8} {size*0.6} {size//2} {size*0.85}Z" fill="#e74c3c"/>',
            "home": f'<path d="M{size//2} 2 L{size-2} {size//2} L{size*0.8} {size//2} L{size*0.8} {size-2} L{size*0.3} {size-2} L{size*0.3} {size//2} L2 {size//2}Z" fill="#333"/>',
        }
        inner = icons.get(name, f'<circle cx="{size//2}" cy="{size//2}" r="{size//2-2}" fill="#333"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">{inner}</svg>'

    def _circle(self, name, size):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}"><circle cx="{size//2}" cy="{size//2}" r="{size//2-2}" fill="#3498db" stroke="#2980b9" stroke-width="1"/></svg>'

    def _rect(self, name, size):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}"><rect x="2" y="2" width="{size-4}" height="{size-4}" rx="4" fill="#2ecc71" stroke="#27ae60" stroke-width="1"/></svg>'

    def _pattern(self, name, size):
        s = size
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s*4}" height="{s*4}" viewBox="0 0 {s*4} {s*4}"><defs><pattern id="grid" width="{s}" height="{s}" patternUnits="userSpaceOnUse"><circle cx="{s//2}" cy="{s//2}" r="3" fill="#95a5a6"/></pattern></defs><rect width="100%" height="100%" fill="#ecf0f1"/><rect width="100%" height="100%" fill="url(#grid)"/></svg>'

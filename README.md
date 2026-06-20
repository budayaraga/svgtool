# SVG Tool 🎨

CLI toolkit for SVG manipulation — optimize, convert, combine, and generate SVGs.

## Features
- Optimize SVG (remove metadata, whitespace, comments)
- Convert SVG to PNG (via cairosvg)
- Resize and scale SVGs
- Extract colors and replace them
- Generate SVG from templates (icons, shapes, patterns)
- Merge multiple SVGs
- Add animations
- SVG validation

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
svgtool optimize input.svg -o output.svg        # Remove bloat
svgtool convert input.svg -f png -o output.png   # SVG to PNG
svgtool resize input.svg --width 200 --height 200
svgtool colors input.svg                          # List all colors
svgtool recolor input.svg --from "#ff0000" --to "#00ff00"
svgtool generate icon --name "star" -o star.svg   # Generate icon
svgtool merge a.svg b.svg -o combined.svg         # Merge SVGs
svgtool validate input.svg                        # Check syntax
```

## License
MIT

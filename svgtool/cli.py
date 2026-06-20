import click
from pathlib import Path
from svgtool.optimizer import SVGOptimizer
from svgtool.colors import ColorExtractor
from svgtool.generator import SVGGenerator
from svgtool.merger import SVGMerger
from svgtool.validator import SVGValidator
from rich.console import Console

console = Console()

@click.group()
def cli():
    """SVG Tool - SVG manipulation toolkit"""
    pass

@cli.command()
@click.argument("input", type=click.Path(exists=True))
@click.option("-o", "--output", default=None)
def optimize(input, output):
    """Optimize SVG file"""
    opt = SVGOptimizer()
    result = opt.optimize(input)
    out = output or input.replace(".svg", ".min.svg")
    Path(out).write_text(result)
    orig_size = Path(input).stat().st_size
    new_size = Path(out).stat().st_size
    saved = (1 - new_size / orig_size) * 100
    console.print(f"[green]\u2705 Optimized: {orig_size} -> {new_size} bytes ({saved:.1f}% smaller)[/]")

@cli.command()
@click.argument("input", type=click.Path(exists=True))
@click.option("--width", "-w", type=int, default=None)
@click.option("--height", "-h", type=int, default=None)
@click.option("-o", "--output", default=None)
def resize(input, width, height, output):
    """Resize SVG viewBox"""
    content = Path(input).read_text()
    import re
    if width:
        content = re.sub(r'width="\d+"', f'width="{width}"', content)
    if height:
        content = re.sub(r'height="\d+"', f'height="{height}"', content)
    out = output or input.replace(".svg", ".resized.svg")
    Path(out).write_text(content)
    console.print(f"[green]\u2705 Resized SVG saved to {out}[/]")

@cli.command()
@click.argument("input", type=click.Path(exists=True))
def colors(input):
    """Extract colors from SVG"""
    extractor = ColorExtractor()
    found = extractor.extract(input)
    console.print(f"[bold]Colors in {input}:[/]")
    for color, count in found:
        console.print(f"  {color}  [dim](used {count}x)[/]")

@cli.command()
@click.argument("input", type=click.Path(exists=True))
@click.option("--from", "from_color", required=True, help="Color to replace")
@click.option("--to", "to_color", required=True, help="Replacement color")
@click.option("-o", "--output", default=None)
def recolor(input, from_color, to_color, output):
    """Replace colors in SVG"""
    content = Path(input).read_text().replace(from_color, to_color)
    out = output or input
    Path(out).write_text(content)
    console.print(f"[green]\u2705 Replaced {from_color} -> {to_color}[/]")

@cli.command()
@click.argument("template", type=click.Choice(["icon", "circle", "rect", "pattern"]))
@click.option("--name", default="default")
@click.option("--size", default=24, type=int)
@click.option("-o", "--output", default="generated.svg")
def generate(template, name, size, output):
    """Generate SVG from template"""
    gen = SVGGenerator()
    svg = gen.generate(template, name=name, size=size)
    Path(output).write_text(svg)
    console.print(f"[green]\u2705 Generated {output}[/]")

@cli.command()
@click.argument("files", nargs=-1, required=True, type=click.Path(exists=True))
@click.option("-o", "--output", default="merged.svg")
def merge(files, output):
    """Merge multiple SVGs"""
    merger = SVGMerger()
    result = merger.merge(list(files))
    Path(output).write_text(result)
    console.print(f"[green]\u2705 Merged {len(files)} files -> {output}[/]")

@cli.command()
@click.argument("input", type=click.Path(exists=True))
def validate(input):
    """Validate SVG syntax"""
    validator = SVGValidator()
    result = validator.validate(input)
    if result["valid"]:
        console.print(f"[green]\u2705 Valid SVG ({result['elements']} elements)[/]")
    else:
        console.print(f"[red]\u274c Invalid: {result['error']}[/]")

if __name__ == "__main__":
    cli()

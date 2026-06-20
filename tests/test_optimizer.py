from svgtool.optimizer import SVGOptimizer
from svgtool.validator import SVGValidator

def test_optimize_removes_comments(tmp_path):
    svg = tmp_path / "test.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg"><!-- comment --><circle cx="50" cy="50" r="40"/></svg>')
    opt = SVGOptimizer()
    result = opt.optimize(str(svg))
    assert "<!--" not in result
    assert "<circle" in result

def test_validate_valid(tmp_path):
    svg = tmp_path / "test.svg"
    svg.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"><circle cx="50" cy="50" r="40"/></svg>')
    v = SVGValidator()
    result = v.validate(str(svg))
    assert result["valid"] is True

def test_validate_invalid(tmp_path):
    svg = tmp_path / "test.svg"
    svg.write_text("<html>not svg</html>")
    v = SVGValidator()
    result = v.validate(str(svg))
    assert result["valid"] is False

"""Generate a millimetre DXF locally with Python 3. No upload or account needed."""
from pathlib import Path

holes = [(10, 10), (90, 10), (90, 70), (10, 70)]
drawing = "0\nSECTION\n2\nHEADER\n9\n$ACADVER\n1\nAC1015\n9\n$INSUNITS\n70\n4\n0\nENDSEC\n0\nSECTION\n2\nENTITIES\n"
drawing += "0\nLWPOLYLINE\n100\nAcDbEntity\n8\n0\n100\nAcDbPolyline\n90\n4\n70\n1\n"
for x, y in [(0, 0), (100, 0), (100, 80), (0, 80)]:
    drawing += f"10\n{x}\n20\n{y}\n"
for x, y in holes:
    drawing += f"0\nCIRCLE\n100\nAcDbEntity\n8\n0\n100\nAcDbCircle\n10\n{x}\n20\n{y}\n30\n0\n40\n3.25\n"
drawing += "0\nENDSEC\n0\nEOF\n"
assert drawing.count("CIRCLE") == 4
with Path("plate.dxf").open("x", encoding="ascii") as output:
    output.write(drawing)

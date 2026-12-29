"""Optional CadQuery example. Export only the flat section for laser cutting."""
import cadquery as cq

plate = cq.Workplane("XY").box(100, 80, 3).faces(">Z").workplane().rect(80, 60, forConstruction=True).vertices().hole(6.5)
assert plate.val().isValid() and len(plate.faces(">Z").wires().vals()) == 5
cq.exporters.exportDXF(plate.section(), "plate-section.dxf")

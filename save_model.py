"""Save a design's parts. Shared by every build.py."""

import os
import zipfile

import FreeCAD as App
import Part


# Colours (red, green, blue, 0 to 255), by the first text found in a part's label.
NEW, TIMBER = (64, 166, 77), (230, 191, 128)  # green: proposed, not on the deck now
COLOURS = [("Fence", (64, 64, 71)), ("Bolt", (26, 26, 26)), ("Screw", (217, 26, 26)), ("Boundary_Ply0", NEW),
           ("Edge_Ply1", NEW), ("Nog", NEW), ("EndBlock", NEW), ("Filler", NEW), ("Trim", (115, 71, 38)),
           ("Decking", (153, 107, 71)), ("Bearer", (115, 128, 153)), ("Ply", TIMBER), ("Joist", TIMBER),
           ("Post", (179, 179, 191)), ("", (217, 217, 217))]


def add_display(path, objects):
    """Save each part as visible and coloured. FreeCADCmd saves no display
    settings, and without them FreeCAD opens the file with every part hidden."""
    views = ""
    for o in objects:
        r, g, b = next(colour for text, colour in COLOURS if text in o.Label)
        views += (f'<ViewProvider name="{o.Name}" expanded="0"><Properties Count="2" TransientCount="0">'
                  '<Property name="Visibility" type="App::PropertyBool"><Bool value="true"/></Property>'
                  '<Property name="ShapeColor" type="App::PropertyColor">'
                  f'<PropertyColor value="{r << 24 | g << 16 | b << 8 | 255}"/></Property></Properties></ViewProvider>')
    with zipfile.ZipFile(path, "a", zipfile.ZIP_DEFLATED) as z:
        z.writestr("GuiDocument.xml", "<?xml version='1.0' encoding='utf-8'?><Document SchemaVersion=\"1\">"
                   f'<ViewProviderData Count="{len(objects)}">{views}</ViewProviderData><Camera settings=""/></Document>')


def save(out_dir, name, parts):
    """Save parts, a list of (label, shape), as <name>.FCStd and <name>.step."""
    doc = App.newDocument(name)
    for label, shape in parts:
        doc.addObject("Part::Feature", label).Shape = shape
    doc.recompute()
    path = os.path.join(out_dir, f"{name}.FCStd")
    doc.saveAs(path)
    add_display(path, doc.Objects)
    Part.export(doc.Objects, os.path.join(out_dir, f"{name}.step"))
    App.closeDocument(doc.Name)

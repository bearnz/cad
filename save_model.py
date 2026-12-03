"""Save a design's parts. Shared by every build.py."""

import os
import zipfile

import FreeCAD as App
import Part


def show_on_opening(path, names):
    """Mark every part visible. FreeCADCmd saves no display settings, and without
    them FreeCAD opens the file with every part hidden."""
    views = "".join(f'<ViewProvider name="{n}" expanded="0"><Properties Count="1" TransientCount="0">'
                    '<Property name="Visibility" type="App::PropertyBool"><Bool value="true"/></Property>'
                    "</Properties></ViewProvider>" for n in names)
    with zipfile.ZipFile(path, "a", zipfile.ZIP_DEFLATED) as z:
        z.writestr("GuiDocument.xml", "<?xml version='1.0' encoding='utf-8'?><Document SchemaVersion=\"1\">"
                   f'<ViewProviderData Count="{len(names)}">{views}</ViewProviderData><Camera settings=""/></Document>')


def save(out_dir, name, parts):
    """Save parts, a list of (label, shape), as <name>.FCStd and <name>.step."""
    doc = App.newDocument(name)
    for label, shape in parts:
        doc.addObject("Part::Feature", label).Shape = shape
    doc.recompute()
    path = os.path.join(out_dir, f"{name}.FCStd")
    doc.saveAs(path)
    show_on_opening(path, [o.Name for o in doc.Objects])
    Part.export(doc.Objects, os.path.join(out_dir, f"{name}.step"))
    App.closeDocument(doc.Name)

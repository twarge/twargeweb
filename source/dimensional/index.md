---
layout: default.liquid
title: Dimensional
---

# Dimensional

{% include "app-icon.liquid" %}

Dimensional is a 3D CAD application for the Mac. A model is a history of features (sketches, extrusions, revolutions, booleans, fillets, chamfers, patterns, sheet-metal bends) that the [springrep](https://github.com/springcraft-ai/springrep) geometry kernel builds again whenever one of them changes. It opens FreeCAD and STEP files, makes drawings, and is free and open source.

![Dimensional: a circle sketched on a block's face, pushed in to make a pocket](/{{page.file.parent}}/Dimensional-Extrude.avif)

## The window

The model has the whole window, and the tools float over it. A rail down the left offers only what applies to what is selected: Sketch and Add with nothing selected; Extrude and Revolve for a sketch; Fillet and Chamfer for edges; the booleans for two bodies. Each has its key beside it, and ⌘F finds any tool by name.

- **Extrude** (E) puts an arrow on the sketch. Drag it and the solid is rebuilt as you go: joined to the body when pulled away, cut out of it when pushed in. Or type the distance. Return makes it one step in the history, and Escape takes it back.
- **The history tree** lists each body's features in order, the way FreeCAD's PartDesign does, with the sketch a pad swept folded under it
- **The view cube** in the corner turns with the model. Click one of its faces to look at that side.
- Two fingers on a trackpad turn the view, Shift slides it, and a pinch zooms. Drag a rectangle or a lasso to select what it surrounds.

## Names that last

Every face a feature makes carries the name the feature gave it: `Pad.end`, `Bore.side`. A fillet refers to its edges by those names, so it survives an edit upstream instead of pointing at "Edge7". A name is never handed to another feature: delete `Pocket` and the next pocket is `Pocket001`, so a fillet that still names `Pocket.e1` is told its edge is gone, rather than quietly finding one on the new pocket.

## Sketching

Sketches are constraint-driven, solved by [ezpz](https://github.com/KittyCAD/ezpz) and spoken in FreeCAD's vocabulary of constraints.

![Sketching on a plane: the tools down the left, the constraints down the right](/{{page.file.parent}}/Dimensional-Sketch.avif)

- Line, polyline, rectangle, centre rectangle, circle, arc, spline, polygon, slot, ellipse, and point, with snapping
- Fillet and chamfer a corner, trim a line back to what crosses it, or offset an outline
- Dimensions are typed in place, and dragging a point moves it as far as its constraints allow
- A sketch on a face follows that face when the solid changes. While it is open the model is cut away at its plane, so what is in front doesn't hide what you're drawing on.
- A constraint that conflicts, or that the sketch already holds, is refused rather than added

## Numbers you can calculate

Every number field is a calculator, worked out by [Calcium](/calcium/). Type `25.4/2`, `sqrt(2)*10`, or `2 in + 1 mm`. Start with `=` and the calculation is kept in the document instead of the number it came to.

A document can also have named values, a line each:

```
peg diameter  = 5 mm
clearance     = 0.1 mm
hole diameter = peg diameter + 2 clearance
```

Use a name in any number field. Change `peg diameter` and everything worked out from it follows: features, sketch dimensions, and the drawings of them. What the model measures can be read back by name too, as `volume of Peg` or `mass of Bracket`. A part can have values of its own, and an instance of it can change them for that one copy.

## Looking at it

**Wireframe** and **X-Ray** draw hidden edges dashed. **Shaded** is lit surfaces with their edges. **Visualized** lights the model in a studio, with a sun casting shadows onto a floor, and shows what each body is made of: aluminum, copper, Delrin, PEEK, polyimide, alumina, glass, fused silica, quartz, or silicon. **Ray-Traced Render** (⇧⌘R) follows light bounce by bounce with Metal ray tracing, so glass bends what is behind it and a mirror is a mirror.

![Section view: the model cut open, with the cut faces hatched](/{{page.file.parent}}/Dimensional-Section.avif)

- **Section view** (⇧⌘X) cuts the model open at a plane and hatches the cut faces. The plane follows its slider as you drag.
- **Surface finishes**: polished, ground, bead blasted, anodized, coated. Visualized draws each one, and a view colours faces by finish.
- **Decals** put a picture on a face, and stay on that face through later edits
- Any part can be shown see-through, whatever it is made of

## Drawings

A drawing lays out views of the model on a sheet, with section views, detail views at a larger scale, dimensions, and a title block. Notes and the title block can quote named values: `Hole {hole diameter}` is drawn as "Hole 5.2 mm" and changes when the value does. Drawings export as PDF and SVG.

## Light and heat

A document can be an optical bench. Place light sources and detectors, and rays are traced against the solids' exact surfaces: bent by each glass's index at the source's wavelength, turned back by mirror coatings, and stopped by everything else. A detector shows its spot diagram.

A thermal study asks where heat goes. Give parts heat loads or fixed temperatures, set the medium and the surroundings, and the inspector gives each part's temperature and the heat crossing between them. A study of a million cells takes about half a second, and runs again whenever a part or a load changes.

## Sheet metal

Give an outline a thickness, bend walls up from its edges with a radius and a gap, and unfold the result flat again beside it with the k-factor of your choice.

## FreeCAD and STEP

![A FreeCAD PartDesign example, rebuilt by springrep](/{{page.file.parent}}/Dimensional-FreeCAD.avif)

FreeCAD documents are imported, not opened: each object is translated into Dimensional's history and rebuilt, and an import report says what was translated, what was approximated (and how), and what was skipped (and why). A STEP file of several solids comes in as a part with a feature for each solid, each in the colour the file gives it.

Exports: STEP, STL, USDZ, a FreeCAD document, drawings as PDF, and renders as JPEG. The Export sidebar keeps them in a list and can bring them up to date in the background after each change, or when the window closes.

## A document you can read

A `.dimensional` document is a folder that the Finder shows as one file, made to be committed to git. The history is plain text, one statement per feature in the order they are built:

```
plate = extrude(outline, length = 5, body = "Bracket")
bore = extrude(hole, throughAll = true, reversed = true, cut = plate)
rounded = fillet(bore, radius = 2, tags = [getCommonEdge(faces = [plate.e0, plate.e1])])
```

Nothing derived is stored. Imported STEP files sit in the package byte for byte, and Export as One File writes the whole document as a single text file, for sending where a folder can't go. Quick Look shows a document's model, to turn about, and each of its drawings.

## Around the system

- **The command line**: the app is also a command that opens no window, for exporting STEP, STL, USDZ, and PDF, rendering a picture, or changing a named value
- **Shortcuts**: Export STEP, Export Drawing, Render Model, Export USDZ, Export STL, and Set Value
- **iCloud Drive**: a Dimensional folder on the Mac and iPad, and the tool settings follow you between devices

## Not there yet

- The rest of the iPad version. It builds and runs, but saving a render, the decal picker, and sketching by finger aren't there yet.
- Assemblies
- STEP export of more than one solid at a time, and colours in STEP export
- A separate colour for each face of an imported STEP solid
- Fillets and chamfers of sketch corners that arcs make

## Support

Dimensional is licensed under Apache 2.0. Please discuss and register issues on [GitHub](https://github.com/twarge/dimensional/issues).

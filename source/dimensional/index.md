---
# Made by scripts/harvest-readmes.py from README.md in dimensional at main (9b6c38b). Change the README, not this page.
layout: default.liquid
title: Dimensional
---

# Dimensional

{% include "app-icon.liquid" %}

Dimensional is a 3D parametric CAD application for the Mac. It uses the marvelous [springrep](https://github.com/springcraft-ai/springrep) geometry kernel to achieve all the modeling you'd expect: extrusions, revolutions, booleans, fillets, chamfers, patterns, even sheet-metal bends. It opens FreeCAD and STEP files, makes drawings, and is free and open source. It needs macOS 27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Extrude-dark.avif">
  <img src="/dimensional/Dimensional-Extrude.avif" alt="Dimensional: a circle sketched on the bracket's top face, pushed 3 mm in by Extrude to make a pocket">
</picture>

## The window

The history is on the left, the selected feature's settings on the right, and the tools float over the model. The rail down the left offers only what applies to what is selected: Sketch and Add with nothing selected, Extrude and Revolve for a sketch, Fillet and Chamfer for edges, the booleans for two bodies. Each tool has a key, and ⌘F finds any of them by name.

- **Extrude** (E) puts an arrow on the sketch. Drag it, or type the distance, and the solid is rebuilt as you go: joined to the body when pulled away, cut out of it when pushed in. Return makes it one step in the history; Escape takes it back.
- **Move** a primitive, a part or an instance with the gizmo that stands on it: drag an arrow or a plane to slide it, an arc to turn it
- **The history tree** lists each body's features in order, as FreeCAD's PartDesign does, with the sketch a pad swept folded under it
- A click picks a face, an edge or a whole solid; a rectangle or a lasso picks what it surrounds. Two fingers turn the view, Shift slides it, a pinch zooms, and the view cube turns to any side.
- Distraction-free mode keeps the toolbar, the panels and the rails out of sight until the pointer goes to them

## Names that last

Every face a feature makes carries the name the feature gave it: `Pad.end`, `Bore.side`. A fillet names its edges that way, so it survives an edit upstream instead of pointing at "Edge7". A name is never handed on: delete `Pocket` and the next pocket is `Pocket001`, so a fillet that named `Pocket.e1` is told its edge is gone rather than finding one on the new pocket.

## Sketching

Sketches are constraint-driven, solved by [ezpz](https://github.com/KittyCAD/ezpz) in FreeCAD's vocabulary of constraints.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Sketch-dark.avif">
  <img src="/dimensional/Dimensional-Sketch.avif" alt="Sketching on the bracket's top face: the tools down the left, the constraints for the rectangle's two selected sides down the right">
</picture>

- Line, polyline, rectangle, centre rectangle, circle, arc, spline, polygon, slot, ellipse and point, with snapping; fillet, chamfer, trim and offset; and Project, which brings the model's edges in to follow
- Dimensions are typed in place, and a dragged point moves as far as its constraints allow. A constraint that conflicts, or that the sketch already holds, is refused.
- A sketch on a face follows the face when the solid changes. While a sketch is open the model is cut away at its plane, so nothing in front hides it.

## Numbers you can calculate

Every number field is a calculator, worked out by [Calcium](/calcium/): `25.4/2`, `sqrt(2)*10`, `2 in + 1 mm`. Start with `=` to keep the calculation instead of the number. A document can also have named values, a line each:

```
peg diameter  = 5 mm
clearance     = 0.1 mm
hole diameter = peg diameter + 2 clearance
```

Use a name in any number field, and everything worked out from it follows when it changes: features, sketch dimensions, drawings. What the model measures reads back by name, as `volume of Peg` or `mass of Bracket`. A part can have values of its own, and an instance of it can change them for that copy.

## Looking at it

**Wireframe** and **X-Ray** dash hidden edges, **Shaded** draws lit surfaces with their edges, and **Visualized** puts the model in a studio, casting shadows onto a floor, each body in its material: aluminum, copper, Delrin, PEEK, polyimide, alumina, glass, fused silica, quartz or silicon. **Ray-Traced Render** (⇧⌘R) follows light bounce by bounce with Metal ray tracing, so glass bends what is behind it and a mirror is a mirror.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Section-dark.avif">
  <img src="/dimensional/Dimensional-Section.avif" alt="The bracket cut open through its bore by the section view, the cut faces hatched">
</picture>

- **Section view** (⇧⌘X) cuts the model open at a plane and hatches the cut, following its slider as you drag
- **Surface finishes** (polished, ground, bead blasted, anodized, coated) are drawn in Visualized, or as colours by finish
- **Decals** put a picture on a face, and stay on it through later edits
- Any part can be shown see-through

## Drawings

A drawing lays out views of the model on a sheet: section views, detail views at a larger scale, and long parts broken short. It dimensions itself from what drives the model, the sketch dimensions, holes, fillets and patterns of the history, and calls out holes with their threads. Notes and the title block can quote named values: `Hole {hole diameter}` reads "Hole 5.2 mm" and changes with the value. Drawings export as PDF and SVG.

## Fasteners and bills of materials

Standard screws, bolts, nuts and washers (ISO and DIN) seat on a hole's edge and follow it, with the thread drawn or cut for real. A bill of materials counts what the design is made of: each body once for every place it is shown, and fasteners by standard, size and length. The inspector sets how many are built, margins, part numbers and costs, and it exports as CSV.

## Light and heat

A document can be an optical bench. Place light sources and detectors, and rays are traced against the solids' exact surfaces: bent by each glass at the source's wavelength, turned back by mirror coatings, stopped by everything else. A detector shows its spot diagram.

A thermal study asks where heat goes. Give parts heat loads or fixed temperatures, set the medium and the surroundings, and the inspector gives each part's temperature and the heat crossing between them. A million cells take about half a second, worked out again whenever a part or a load changes.

## Sheet metal

Give an outline a thickness, bend walls up from its edges with a radius and a gap, and unfold the result flat beside it with the k-factor of your choice.

## FreeCAD and STEP

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-FreeCAD-dark.avif">
  <img src="/dimensional/Dimensional-FreeCAD.avif" alt="FreeCAD's PartDesign example imported: its features in the history, rebuilt by springrep">
</picture>

FreeCAD documents are imported, not opened: each object becomes a feature of Dimensional's history and is built again, and an import report says what was translated, what was approximated and what was skipped, and why. A STEP file of several solids comes in as a part with a feature for each, in the file's colours.

Dimensional exports STEP, STL, USDZ, a FreeCAD document, drawings as PDF, renders as JPEG and bills of materials as CSV. The Export sidebar keeps a list of exports and brings them up to date in the background after each change, or when the window closes.

## A document you can read

A `.dimensional` document is a folder the Finder shows as one file, made to be committed to git. The history is plain text, one statement per feature in the order they are built:

```
plate = extrude(outline, length = 5, body = "Bracket")
bore = extrude(hole, throughAll = true, reversed = true, cut = plate)
rounded = fillet(bore, radius = 2, tags = [getCommonEdge(faces = [plate.e0, plate.e1])])
```

Nothing derived is stored, and imported STEP files sit in the package byte for byte. Export as One File writes the whole document as a single text file, for where a folder can't go. Quick Look shows a document's model, to turn about, and each of its drawings.

## Around the system

- **The command line**: the app is also a command that opens no window, to export STEP, STL, USDZ, PDF and bills of materials, render a picture, or change a named value
- **Shortcuts**: Export STEP, Export Drawing, Render Model, Export USDZ, Export STL and Set Value
- **iCloud Drive**: a Dimensional folder, and the tool settings follow you between devices

## Not there yet

- The rest of the iPad version: it builds and runs, but saving a render, the decal picker and sketching by finger aren't there yet
- Assemblies
- Colours in STEP export, and a colour for each face of an imported STEP solid
- Fillets and chamfers of sketch corners that arcs make

## Support

Dimensional is licensed under Apache 2.0. Please discuss and register issues on [GitHub](https://github.com/twarge/dimensional/issues). To build Dimensional or work on it, see [docs/development.md](https://github.com/twarge/dimensional/blob/main/docs/development.md).

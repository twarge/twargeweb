---
# Made by scripts/harvest-readmes.py from README.md in dimensional at main (5c39624). Change the README, not this page.
layout: default.liquid
title: Dimensional
---

# Dimensional

{% include "app-icon.liquid" %}

Dimensional is a 3D parametric CAD application for the Mac. It uses the marvelous [springrep](https://github.com/springcraft-ai/springrep) geometry kernel for all the modeling you'd expect: extrusions, revolutions, booleans, fillets, chamfers, patterns, threads, even sheet-metal bends. It opens FreeCAD and STEP files, makes drawings, solves stress, heat and vibration, and is free and open source. It needs macOS 27.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Visualized-dark.avif">
  <img src="/dimensional/Dimensional-Visualized.avif" alt="The Widget shown in Visualized render mode.">
</picture>


## User interface

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Model-dark.avif">
  <img src="/dimensional/Dimensional-Model.avif" alt="The Widget shaded in the window: its parts and bodies in the history on the left, small pictures of its drawings under them, the tools floating over the model">
</picture>

A list of features is on the left, the selected feature's settings on the right, and the tools float over the model. The rail down the left offers what applies to what is selected: Sketch and Add with nothing selected, Extrude and Revolve for a sketch, Fillet and Chamfer for edges, the booleans for two bodies. Each tool has a key, and ⌘F finds any of them by name. 

- **The history tree** lists each body's features in order, as FreeCAD's PartDesign does. The Widget's tree has the Widget Assembly, its bodies inside it, and the Widget Screw as a part inside that, with the sketch a feature swept folded under it.
- **The crumb** over the model says where you are: `The Widget › Widget Assembly › Main Shaft › Sketch003`. A click on a piece goes back out to it and selects it, and click, pause, click on the last one renames it. View ▸ Breadcrumbs puts it away.
- **Isolate** (⌥⌘I) draws one body or part alone and frames it. Isolate the Widget Screw to work on it without the bases in the way; Exit, or ⌥⌘I again, brings the rest back and the view to where it was.
- **Drag** a body or a part to move it. It snaps to the faces, holes and shafts of the things around it, and Return keeps the snap as a mate. The gizmo on a selected thing slides it along an arrow or a plane, or turns it about an arc.
- A click picks a face, an edge or a whole solid, and Shift-click or Command-click adds one or takes it back out. Option-click picks a whole body. A rectangle or a lasso picks what it surrounds. Two fingers turn the view, Shift slides it, a pinch zooms, and the view cube turns to any side.
- **The keyboard alone** reaches all of it. Tab goes between the model and the history. On the model, → and ← step through the solids, ↓ goes in to a solid's faces and a face's edges, ↑ comes back out, Return opens what is picked, ⌥ with an arrow turns the view, and ⌘= and ⌘− zoom. In a sketch the arrows step through its lines and points; in the history they move, open and shut the rows.
- Distraction-free mode keeps the toolbar, the panels and the rails out of sight until the pointer goes to them.
- **New Window for Document** (⌥⌘N) opens a second window on the same document, for a second screen. A change in one shows in both, and one Undo takes it back.

## Names that last

Every face a feature makes carries the name the feature gave it. The Brass Cap's fillet is on `Extrude004.end`, its top face, so it survives an edit upstream instead of pointing at "Face7". A name is never handed on: delete `Hole003` and the next hole is `Hole004`, so the pattern that copied it round the cap is told it is gone rather than copying the new hole.

What a feature refers to can be changed where it is shown. Beside each reference in the Inspector, a pick button hands the next clicks on the model to that reference: one click for a single thing, and for a list a click adds a face or an edge and a second click takes it off. While you pick, the view is rolled back to before the feature, so what it lists is lit and what can be added is there to click. A feature picked in the sidebar lights what it made on the model: a fillet its rounds, a hole its walls, a pocket its walls and floor.

## Sketching

Sketches are constraint-driven, solved by [ezpz](https://github.com/KittyCAD/ezpz) in FreeCAD's vocabulary of constraints. The Main Shaft is one sketch, the half profile of the shaft, revolved about its centerline. Each handle is a revolved profile too, rounded off at its end by a B-spline.

- Line, polyline, rectangle, centre rectangle, circle, arc, spline, polygon, slot, ellipse and point, with snapping; fillet, chamfer, trim and offset; and Project, which brings the model's edges in to follow.
- **Dimension** (D) works out the kind from what is clicked and where the number goes, as on a drawing: a circle's diameter, an arc's radius, the angle between two lines, the gap between parallel ones. For a point beside a centerline, put the number past the centerline and it gives the distance across, as a turned part is sized. The Main Shaft's profile is dimensioned that way: 31.75 across at its foot, 19 across at its top.
- Dimensions are typed in place, and a dragged point moves as far as its constraints allow. A constraint that conflicts, or that the sketch already holds, is refused; a dimension goes on instead as a reference, in brackets, which measures and does not drive.
- A sketch on a face follows the face when the solid changes. While a sketch is open the model is cut away at its plane, so nothing in front hides it.
- A sketch that has been built from is put away, and the eye on its row shows it again, drawn over the solid it made.

## Numbers you can calculate

Every number field is a calculator, worked out by [Calcium](/calcium/): `25.4/2`, `sqrt(2)*10`, `2 in + 1 mm`. Start with `=` to keep the calculation instead of the number. A document also has named values, a line each. The Widget's are:

```
wood base size      = 10 cm
wood base thickness = 19 mm
metal base size     = 76.2 mm
metal base round    = 57.2 mm
cryogenic mate      = 19 mm
```

Use a name in any number field, and everything worked out from it follows when it changes: features, sketch dimensions, drawings. The Turned Base's bore and the spigot under the Main Shaft are both `cryogenic mate`, so changing it to 20 mm widens both and they still fit. What the model measures reads back by name, as `volume of Main Shaft` or `mass of Brass Cap`. A part or a body can have values of its own: the Widget Screw has `cap diameter`, which only it sees, and an instance of a part can change them for that copy. A document's values, and each part's, have a row in the sidebar that shows them in the Inspector, as text or as what each line comes to.

## Looking at it

**Wireframe** and **X-Ray** dash hidden edges, **Shaded** draws lit surfaces with their edges, and **Visualized** puts the model in a studio, casting shadows onto a floor that fades out before it reaches a horizon. Each body is drawn in its material: the Widget's wood, aluminum, brass and steel. The full list has the metals (aluminum, steel, stainless steel, cast iron, copper, brass), the plastics (Delrin, PEEK, nylon, ABS, PTFE, PMMA, polyimide), glass and ceramics, silicon and wood. The **Materials** sidebar shows what the design is made of and what it weighs, and gives a material to the selected solids with a click, or to one solid by dragging it there.

On a Mac with Metal ray tracing, Visualized is ray traced live: soft shadows, and reflections of everything in everything, while you turn the model as much as when it is still. **View ▸ Lighting** chooses how it is lit: the white Studio, Blue & Red, a hard Spotlight or a Sunset. **View ▸ Turn Model in Fixed Lighting** keeps the lights where you are, so turning the view turns the model under them as on a turntable. **View ▸ Floor** takes the floor away, and **View ▸ Grid** rules it in round units that subdivide as you zoom in. **Ray-Traced Render** (⇧⌘R) follows light bounce by bounce, so glass bends what is behind it and a mirror is a mirror.

A big model sheds detail while you turn it, to keep up, and has it all back the moment you stop; **Settings ▸ Detail while the view moves** says how much, from Off to Aggressive.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Cutaway-dark.avif">
  <img src="/dimensional/Dimensional-Cutaway.avif" alt="The Widget cut open through its middle: the screw's steel shaft down the Main Shaft's bore, the bases and the brass cap in section, the cut faces hatched">
</picture>

- **Section view** (⇧⌘X) cuts the model open at a plane and hatches the cut, following its slider as you drag. Cut through the Widget's middle, it shows the screw running down the shaft's tapped bore.
- **Surface finishes** (polished, ground, bead blasted, anodized, coated) are drawn in Visualized, or as colours by finish.
- **Decals** put a picture on a face, and stay on it through later edits.
- Any part can be shown see-through.

## Drawings

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Drawing-dark.avif">
  <img src="/dimensional/Dimensional-Drawing.avif" alt="The Turned Base's drawing at 2:1: its front and top views dimensioned, its three holes called out on a 42 mm bolt circle, and a picture of the flange beside them">
</picture>

A drawing lays out views of the model on a sheet. The Widget has four: the whole assembly, and one each of the Turned Base, the Metal Base and the Main Shaft. A drawing dimensions itself from what drives the model: the sketch dimensions, holes, fillets, chamfers and patterns of the history. The Turned Base's sheet, at 2:1, calls out its bore as Ø19 THRU and its three holes as Ø3.26 THRU, equally spaced on a Ø42 bolt circle. Drawings have section views, detail views at a larger scale, and long parts broken short. A picture of the part, isometric, dimetric or trimetric, goes in the room the other views leave. Any view, or the whole sheet, can be shaded. Notes and the title block can quote named values: `Bore {cryogenic mate}` reads "Bore 19 mm" and changes with the value. Drawings export as PDF and SVG.

## Fasteners and bills of materials

Standard screws, bolts, nuts and washers (ISO, DIN and ASME) seat on a hole's edge and follow it, with the thread drawn or cut for real. Fasten puts one in every hole of a Hole feature, from the rail or from the hole's own inspector. The Widget's plate is held down by four brass DIN 96 wood screws, and the turned base by three button-head #4-40 screws, ⁷⁄₁₆ inch long. A wood screw comes to a point, and a hole made for one is its pilot where it is blind and the clearance for its shank where it goes right through.

Threads can be modelled too. The Widget Screw's 1/2-13 thread is cut into its steel shaft, and each handle has a #10-24 thread on its end.

A bill of materials counts what the design is made of: each body once for every place it is shown, so the Widget has four handles, and fasteners by standard, size and length. The inspector sets how many are built, margins, part numbers and costs, and it exports as CSV.

## Studies

A study asks how the design holds up. It is opened like a drawing, by its row in the sidebar, with its fixtures and loads listed under it. Its results are on the parts while it is open, and Done leaves it. The Widget has six. The five mechanical ones hold the wood base by its bottom face:

- **Stress**: a 100 N push on the side of the shaft. The most stressed is the shaft's foot, at 3.3 MPa, a factor of safety of 83. Parts are coloured by their stress, their movement or their factor of safety, striped where they are past yield, or drawn faint with an isosurface round where they are most stressed, as here.
- **Modes**: the frequencies the Widget rings at, and the shape of each. It shows the second.
- **Shock**: a 50 g, 11 ms half-sine knock through the base.
- **Vibration**: what random shaking does.
- **Drop**: the Widget dropped a metre onto a hard floor.
- **Thermal**: the brass cap's holes held at 100 °C, in air at 25 °C. The inspector gives each part's temperature and the heat crossing between them.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Stress-dark.avif">
  <img src="/dimensional/Dimensional-Stress.avif" alt="The Widget's stress study: the parts drawn faint, the screw's threads showing through, and an isosurface round the foot of the shaft where the push stresses it most, with the scale beneath">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-Thermal-dark.avif">
  <img src="/dimensional/Dimensional-Thermal.avif" alt="The Widget's thermal study: the brass cap and handles at 100 °C, the shaft and plate warm, the wood base coolest at 29 °C, with the scale beneath">
</picture>

Studies are solved apart from the model, so moving a part never waits on one: the open study as soon as the edits stop, the others in the background, and the Solve tile on the right rail plays and pauses them. A million cells take about half a second. A study keeps the view its results are looked at from, and what it finds is kept in the system's cache folder, so a document reopened shows its results without solving them again. A study need not be of the whole model: begun with some bodies selected, it is of those alone, and the rest are drawn faint. Each is a file of its own in the document's `Studies` folder.

## Light

A document can also be an optical bench. Place light sources and detectors, and rays are traced against the solids' exact surfaces: bent by each glass at the source's wavelength, turned back by mirror coatings, stopped by everything else. A detector shows its spot diagram.

## Sheet metal

Give an outline a thickness, bend walls up from its edges with a radius and a gap, and unfold the result flat beside it with the k-factor of your choice.

## FreeCAD and STEP

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/dimensional/Dimensional-FreeCAD-dark.avif">
  <img src="/dimensional/Dimensional-FreeCAD.avif" alt="FreeCAD's PartDesign example imported: its features in the history, rebuilt by springrep">
</picture>

FreeCAD documents are imported, not opened: each object becomes a feature of Dimensional's history and is built again, and an import report says what was translated, what was approximated and what was skipped, and why. A STEP file of several solids comes in as a part with a feature for each, in the file's colours.

Dimensional exports STEP, STL, USDZ, a FreeCAD document, drawings as PDF, renders as JPEG and bills of materials as CSV. The Export sidebar keeps a list of exports and brings them up to date in the background after each change. The Widget's list has one, its render: a picture the document keeps, ray traced at 2048 × 2048 from a view it remembers. Open, a render is a frame on the model that you go on turning and zooming; the picture fades in when the view rests, and a lock holds the view.

## A document you can read

A `.dimensional` document is a folder the Finder shows as one file, made to be committed to git. The history is plain text, in a notation called Cadmium, one statement per feature. A body is written whole: its name, and in braces what is done to it, in order. This is the Widget's Turned Base:

```
`Turned Base` = body(position = [0, 0, 26], material = "aluminum") {
  Sketch001 = sketch(on = Extrude.end, hidden = true) {
    e0 = circle(center = [var 0, var 0], radius = var 28.6)
    e1 = circle(center = [var 0, var 0], radius = var 9.5)
    coincident([e0.center, ORIGIN])
    diameter(e0, 57.2, formula = "metal base round")
    coincident([e1.center, e0.center])
    diameter(e1, 19, formula = "cryogenic mate")
  }

  Extrude001 = extrude(Sketch001, length = 6.09, regions = ["e0"], formulas = { length = "metal base thickness" })
  Chamfer002 = chamfer(length = 3, tags = [getCommonEdge(faces = [Extrude001.end, Extrude001.e0])])
  ...
  Hole001 = hole(Sketch002, throughAll = true, thread = { size = "#4-40 UNC" }, clearance = true)
}
```

The Widget's package holds `model.cadmium`, the assembly in `Parts/`, a file for each drawing in `Drawings/` and each study in `Studies/`, the render in `exports.cadmium`, and its values as Calcium in `values.calcium` and `Values/`. Nothing derived is stored, imported STEP files sit in the package byte for byte, and whatever else you keep in the folder is left alone. Export as One File writes the whole document as a single text file, for where a folder can't go. Quick Look shows a document's model, to turn about, and each of its drawings.

## Around the system

- **Claude, Codex and other agents** can read and change a document through Dimensional's MCP server: read its Cadmium, edit it, check it, render it and solve its studies
- **The command line**: the app is also a command that opens no window, to export STEP, STL, USDZ, PDF and bills of materials, render a picture, or change a named value
- **Shortcuts**: Export STEP, Export Drawing, Render Model, Export USDZ, Export STL and Set Value
- **iCloud Drive**: a Dimensional folder, and the tool settings follow you between devices

## Not there yet

- The rest of the iPad version: it builds and runs, but saving a render, the decal picker and sketching by finger aren't there yet
- Mates from a pattern of holes, and mechanisms that move
- Colours in STEP export, and a colour for each face of an imported STEP solid
- Fillets and chamfers of sketch corners that arcs make

## Support

Dimensional is licensed under Apache 2.0. Please discuss and register issues on [GitHub](https://github.com/twarge/dimensional/issues). To build Dimensional or work on it, see [docs/development.md](https://github.com/twarge/dimensional/blob/main/docs/development.md).

---
name: diagram-playground
description: Interview the user to identify diagram elements, topology, geometric constraints, and allowed degrees of freedom; then generate a constrained HTML/SVG playground for exact direct manipulation, layout export, and later cleanup/integration.
---

# Constrained Diagram Playground Skill

Use this skill when the user wants to construct or refine a conceptual diagram whose **semantic topology is mostly known** but whose **geometry should be adjusted manually**.

The central method is:

> **Specify the invariants first. Expose only the remaining degrees of freedom.**

Do not use generative image editing for exact layout once the user wants deterministic placement.

---

## 1. Core distinction: content, topology, geometry

Treat these as separate layers.

### Content
What exists:
- titles
- node types
- node counts
- node labels
- connector labels
- brackets/braces/containers
- annotations
- legends

### Topology
What is related to what:
- connector endpoints
- directionality
- one-way / two-way
- grouping membership
- nesting
- parent/child relationships
- which bracket contains which elements

Topology is normally **fixed** once the user confirms it.

### Geometry
How the fixed topology is drawn:
- x/y position
- row/column
- width/height
- arrow angle
- endpoint attachment point
- label offset
- bracket width
- alignment
- spacing
- margins

The playground should expose only geometry the user has said may vary.

---

# 2. Interview workflow

Interview adaptively. Do not dump a long questionnaire when the answer is already inferable from a reference image, prior diagram, or the user's prose.

Before asking anything:
1. Inspect all attached references.
2. Extract any element counts, labels, connectivity, grouping, and obvious constraints.
3. State the inferred specification compactly.
4. Ask only about unresolved, load-bearing choices.

If the user provides a reference diagram and says it is basically correct, treat its **topology and relative intent as canonical** unless explicitly changed.

## Round A — Elements and topology

Resolve:

### Nodes
For each node class:
- label
- count
- shape
- approximate size
- whether instances share a style

Example:
- 4 × `Subculture`
- 2 × `Ritual`
- 4 × `Self`

### Connectors
For each connector or connector class:
- source
- target
- directed / double-headed / undirected
- straight / curved / elbow
- label
- whether endpoint attachment is semantic or merely graphical

Example:
- Subculture 1 ↔ Ritual 1, label `Formation`
- Ritual 1 ↔ Self 2
- Ritual 1 ↔ Self 3

### Grouping devices
Resolve:
- brackets
- braces
- containers
- bands
- swimlanes
- labels
- which elements each grouping spans

Example:
- one upper bracket spanning all four Subcultures
- lower bracket 1 spanning Self 1–2
- lower bracket 2 spanning Self 3–4

Do not proceed until element counts and connectivity are unambiguous.

---

## Round B — Constraints and degrees of freedom

For each class of element, determine **what may move and what must remain invariant**.

Use this vocabulary.

### Mobility
Each element can permit:
- `fixed`
- `x-only`
- `y-only`
- `xy`
- `width-only`
- `height-only`
- `resize`
- `rotate`

For conceptual diagrams, default to the narrowest freedom consistent with the user's request.

Examples:
- boxes: `x-only`
- brackets: `x-only + width`
- arrow endpoints: `xy`
- formation label: follows arrow midpoint
- row y-values: fixed

### Alignment constraints
Possible constraints:
- same x center
- same y center
- same left edge
- same right edge
- equal width
- equal height
- equal horizontal spacing
- equal vertical spacing
- centered over a group
- centered under a group

### Connector constraints
Possible constraints:
- endpoint fixed to node center
- endpoint snapped to nearest box edge
- endpoint draggable along one box edge
- endpoint fully free
- arrow must remain straight
- arrow must remain vertical
- arrow must remain horizontal
- two arrows symmetric around a vertical axis
- multiple arrows parallel
- angle freely adjustable
- label follows midpoint
- label separately draggable

### Bracket constraints
Possible constraints:
- fixed membership
- x translation
- width adjustment
- y fixed
- label follows bracket center
- bracket automatically spans member extents
- bracket independent from members

### Global constraints
Possible constraints:
- fixed canvas size
- working margins
- grid
- snap increment
- alignment guides
- collision avoidance
- row locks
- column locks
- keep all content inside export bounds

---

# 3. Ask about constraint intent, not implementation trivia

Good question:

> “Should the two arrows from Ritual 1 remain symmetric around vertical as you drag the Self boxes, or should their endpoints be independently adjustable?”

Poor question:

> “Should I use an SVG marker with orient=auto-start-reverse?”

Implementation belongs to the skill, not the interview.

---

# 4. Constraint summary before generation

Before creating the playground, present a compact specification in this form:

## Elements
- 4 Subculture boxes
- 2 Ritual boxes
- 4 Self boxes
- 5 double-headed Formation arrows
- 1 Society bracket
- 2 Body brackets

## Fixed topology
- `Subculture 1 ↔ Ritual 1`
- `Subculture 2 ↔ Ritual 2`
- `Ritual 1 ↔ Self 2`
- `Ritual 1 ↔ Self 3`
- `Ritual 2 ↔ Self 4`
- Society bracket spans all Subcultures
- Body bracket A spans Self 1–2
- Body bracket B spans Self 3–4

## Editable geometry
- boxes: horizontal movement only
- brackets: horizontal movement + width
- arrow endpoints: free x/y
- labels: follow arrow midpoint
- row heights: fixed

## Invariants
- counts and labels fixed
- arrow directionality fixed
- arrow topology fixed
- bracket membership fixed

Ask:

> “Anything here wrong or missing?”

If the user has already explicitly specified all of this, do not ask for confirmation; generate.

---

# 5. Playground implementation

Generate a **standalone HTML file** using:
- inline SVG
- CSS
- vanilla JavaScript
- Pointer Events
- no remote dependencies

The playground is a deterministic drafting tool, not a design generator.

## Required behavior

### Direct manipulation
- draggable elements visibly indicate selection
- drag constraints are enforced continuously
- prohibited motion is impossible, not merely discouraged
- arrow endpoints use visible handles when endpoint angle is editable
- bracket width handles are visible if width is editable

### Accessible alternative
For each selected element, provide numeric controls or nudge buttons for every permitted degree of freedom:
- x
- y
- width
- endpoint x/y
- angle where applicable

Do not make dragging the only way to edit.

### Export
Always include:
- **Download SVG**
- **Download layout JSON**
- **Reset**

Usually include:
- toggle grid
- snap-to-grid
- alignment guides

Only include controls that actually work.

---

# 6. Layout JSON is canonical geometry

The playground's JSON export should contain semantic IDs, raw geometry, and the topology the geometry belongs to: which nodes each arrow joins and which nodes each bracket spans. Without the topology, a later session cannot tell a deliberate asymmetry from an accident when it cleans up.

Recommended structure:

```json
{
  "canvas": {"width": 1800, "height": 950},
  "nodes": {
    "sub1": {"x": 550, "y": 150, "w": 230, "h": 78, "label": "Subculture"},
    "ind1": {"x": 550, "y": 396, "w": 230, "h": 78, "label": "Individual"}
  },
  "brackets": {
    "society": {"x1": 400, "x2": 1650, "y": 92, "side": "top", "label": "Society as Structural Coupling", "members": ["sub1"]}
  },
  "arrows": {
    "up1": {"from": "sub1", "to": "ind1", "x1": 550, "y1": 190, "x2": 550, "y2": 356, "label": "Formation", "heads": "both"}
  }
}
```

A node's `x` and `y` give its centre. `from`, `to` and `members` hold node IDs.

If the user later uploads this JSON, treat it as the canonical geometry. When a playground has to be regenerated after a change request, build it from the user's latest exported JSON, so that the placement they did by hand survives.

---

# 7. Cleanup after manual layout

When the user asks to clean or integrate the final diagram:

Preserve their geometry.

Only make small corrections unless explicitly authorized:
- straighten lines that are visually intended to be vertical/horizontal
- make nearly equal spacings exactly equal
- center labels precisely
- make paired angles exactly symmetric if clearly intended
- normalize box dimensions
- clean bracket curvature
- improve stroke, type, and color
- crop viewBox to sensible bounds while preserving margins

Do **not**:
- reflow the composition
- change topology
- move deliberately offset elements into alignment
- “fix” asymmetries that may encode meaning

When uncertain whether an irregularity is intentional, preserve it.

---

# 8. Reference-image rule

If a reference image or SVG is supplied:

1. Inspect it first.
2. Reconstruct its semantic graph.
3. Distinguish apparent sloppiness from intentional asymmetry.
4. Use exact coordinates from an attached layout JSON when available.
5. Never infer a missing semantic link just because a symmetric layout would look prettier.

The user's diagram is an argument, not decoration.

---

# 9. Arrow semantics

For double-headed arrows, both arrowheads must point **outward**:

`←────────→`

Use an SVG marker with `orient="auto-start-reverse"` or equivalent correct geometry.

Do not accidentally render:
`→────────→`
or
`←────────←`

---

# 10. Constraint types to actively suggest

Suggest these when relevant, but do not impose them:

- equal spacing among siblings
- exact vertical/horizontal alignment
- symmetric arrow angles
- snap arrow endpoints to box edges
- lock row y-values
- bracket automatically spans selected members
- margin reservation for future movement
- angle readout
- coordinate readout
- centerline guides
- duplicate element
- undo/redo

The user may prefer manual imperfection over automatic constraint.

---

# 11. Default visual style

Unless the user requests otherwise:
- neutral background
- thin dark strokes
- restrained semantic color
- rounded rectangles
- simple brackets
- clear sans-serif labels
- no gradients unless the diagram benefits materially
- no shadows unless needed to separate editing affordances
- large working margins
- export without editing handles or grid

Editing UI and exported diagram should be visually distinct:
- handles/guides visible only in playground
- clean SVG export contains no handles, grid, or drag zones

---

# 12. Failure conditions

Do not generate the playground yet if any of these remain materially ambiguous:
- number of elements
- arrow topology
- arrow directionality
- bracket/group membership
- whether an apparent alignment is semantic
- whether an element should be independently movable

Ask one compact clarification question covering only the unresolved items.

---

# 13. Finalization workflow

Typical sequence:

1. Interview
2. Constraint summary
3. Generate constrained playground
4. User drags elements
5. User exports layout JSON/SVG
6. User uploads final layout
7. Normalize only intended near-equalities
8. Export cleaned SVG
9. Optionally embed SVG into a larger HTML explainer

At stages 3–7, prefer deterministic SVG/HTML tooling over generative image tools.

---

# 14. Worked example: Structural Coupling diagram

The Structural Coupling diagram is the case this skill was developed on. Its spec file is not shipped with the skill. A playground must be able to express what that diagram needed:
- fixed topology
- x-only box dragging
- bracket x/width manipulation
- freely adjustable arrow endpoints
- double-headed outward arrows
- deliberately empty columns
- deliberately unlinked nodes
- manual geometry followed by exact cleanup

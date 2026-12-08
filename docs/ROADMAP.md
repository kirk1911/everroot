# EVERROOT - plan

## Project purpose and current stage

EVERROOT is a text-based economic strategy in Python with aggregated population simulation,
batch logistics, and an interactive 2D economic diagram.

**The current stage is only Stage 1: minimal project structure and an empty application window.
Game mechanics are not part of this stage.**

## Technology and architecture constraints

- Python 3.12+ and PySide6 with Qt Graphics View.
- Use pytest for tests.
- Use dataclasses and typing where appropriate for the model.
- The initial save format is JSON.
- Simulation is independent from UI.
- Resources use stable IDs.
- Do not use global state or premature complex abstractions.
- Population remains aggregated.
- Do not implement multiplayer, servers, cloud services, or external game assets.
- Implement only the explicitly selected stage.

## Stage 1 - minimal structure and application window

Create a minimal Python 3.12+ and PySide6 application that shows a window titled **EVERROOT**.
Do not implement game logic or economy mechanics.

Completion criteria:

- the application starts;
- the window is displayed with the title EVERROOT;
- the project structure is understandable;
- pytest runs and passes.

Stop after Stage 1 until a later stage is requested.

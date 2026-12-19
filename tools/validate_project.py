#!/usr/bin/env python3
from pathlib import Path
root = Path(__file__).resolve().parent.parent
required = ["project.godot", "export_presets.cfg", "icon.svg",
            "scenes/main/main.tscn", "scenes/main/main.gd",
            "assets/models/cafe_building.glb", "assets/models/coffee_machine.glb",
            "assets/models/customer.glb", "docs/GDD.md"]
missing = [p for p in required if not (root / p).exists()]
if missing:
    raise SystemExit(f"Missing: {missing}")
print("project files OK")
